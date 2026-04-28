from uuid import uuid4

from app.constants import (
    ACTION_REQUEST_ASSIGNED,
    ACTION_REQUEST_CREATED,
    ACTION_STATUS_CHANGED,
    ENTITY_SERVICE_REQUEST,
    REQUEST_TITLE_MIN_LENGTH,
    ROLE_TECHNICIAN,
    SERVICE_REQUEST_CODE_PREFIX,
    SERVICE_REQUEST_CODE_SUFFIX_LENGTH,
    STATUS_ASSIGNED,
    STATUS_CANCELLED,
    STATUS_COMPLETED,
    STATUS_IN_PROGRESS,
    STATUS_NEW,
    VALID_PRIORITIES,
    VALID_TECHNICIAN_STATUS_TRANSITIONS,
)
from app.models.service_request import ServiceRequest
from app.repositories.client_repository import find_client_by_code
from app.repositories.request_repository import (
    assign_request_to_user,
    find_all_requests,
    find_assignable_requests,
    find_request_by_code,
    find_requests_by_assigned_user,
    insert_request,
    update_request_status,
)
from app.repositories.user_repository import find_user_by_username
from app.services.activity_log_service import create_activity_log
from app.utils.validators import clean_labeled_input, has_min_length


def generate_request_code() -> str:
    random_suffix = uuid4().hex[:SERVICE_REQUEST_CODE_SUFFIX_LENGTH].upper()
    return f"{SERVICE_REQUEST_CODE_PREFIX}-{random_suffix}"


def normalize_text(value: str) -> str:
    return clean_labeled_input(value)


def validate_required_text(value: str) -> bool:
    return bool(value and value.strip())


def validate_priority(priority: str) -> bool:
    return priority in VALID_PRIORITIES


def build_safe_request_data(request_document: dict) -> dict:
    return {
        "id": str(request_document.get("_id")),
        "request_code": request_document.get("request_code"),
        "client_code": request_document.get("client_code"),
        "title": request_document.get("title"),
        "description": request_document.get("description"),
        "priority": request_document.get("priority"),
        "status": request_document.get("status"),
        "created_by": request_document.get("created_by"),
        "assigned_to": request_document.get("assigned_to"),
        "created_at": request_document.get("created_at"),
        "updated_at": request_document.get("updated_at"),
    }


def create_service_request(
    client_code: str,
    title: str,
    description: str,
    priority: str,
    created_by: str,
) -> str:
    clean_client_code = normalize_text(client_code).upper()
    clean_title = normalize_text(title)
    clean_description = normalize_text(description)
    clean_priority = normalize_text(priority).upper()

    if not validate_required_text(clean_client_code):
        raise ValueError("Il codice cliente è obbligatorio.")

    existing_client = find_client_by_code(clean_client_code)

    if not existing_client:
        raise ValueError("Cliente non trovato. Verifica il codice cliente.")

    if not existing_client.get("is_active"):
        raise ValueError("Cliente non attivo. Non puoi creare richieste per questo cliente.")

    if not has_min_length(clean_title, REQUEST_TITLE_MIN_LENGTH):
        raise ValueError(
            f"Il titolo richiesta deve contenere almeno {REQUEST_TITLE_MIN_LENGTH} caratteri."
        )

    if not validate_priority(clean_priority):
        raise ValueError(f"Priorità non valida: {priority}")

    request_code = generate_request_code()

    existing_request = find_request_by_code(request_code)

    if existing_request:
        raise ValueError("Codice richiesta già esistente. Riprova.")

    service_request = ServiceRequest(
        request_code=request_code,
        client_code=clean_client_code,
        title=clean_title,
        description=clean_description,
        priority=clean_priority,
        status=STATUS_NEW,
        created_by=created_by,
    )

    request_id = insert_request(service_request.to_document())

    create_activity_log(
        entity_type=ENTITY_SERVICE_REQUEST,
        entity_code=request_code,
        action=ACTION_REQUEST_CREATED,
        performed_by=created_by,
        details={
            "client_code": clean_client_code,
            "title": clean_title,
            "priority": clean_priority,
            "status": STATUS_NEW,
        },
    )

    return request_id


def get_requests_summary() -> list[dict]:
    requests = find_all_requests()

    return [
        build_safe_request_data(request)
        for request in requests
    ]


def get_assignable_requests_summary() -> list[dict]:
    requests = find_assignable_requests()

    return [
        build_safe_request_data(request)
        for request in requests
    ]


def get_assigned_requests_summary(username: str) -> list[dict]:
    clean_username = normalize_text(username).lower()

    requests = find_requests_by_assigned_user(clean_username)

    return [
        build_safe_request_data(request)
        for request in requests
    ]


def assign_request(
    request_code: str,
    technician_username: str,
    performed_by: str | None = None,
) -> bool:
    clean_request_code = normalize_text(request_code).upper()
    clean_technician_username = normalize_text(technician_username).lower()
    clean_performed_by = normalize_text(performed_by or "system").lower()

    if not validate_required_text(clean_request_code):
        raise ValueError("Il codice richiesta è obbligatorio.")

    if not validate_required_text(clean_technician_username):
        raise ValueError("Lo username del tecnico è obbligatorio.")

    existing_request = find_request_by_code(clean_request_code)

    if not existing_request:
        raise ValueError("Richiesta non trovata. Verifica il codice richiesta.")

    if existing_request.get("status") in [STATUS_COMPLETED, STATUS_CANCELLED]:
        raise ValueError("Non puoi assegnare una richiesta completata o annullata.")

    technician = find_user_by_username(clean_technician_username)

    if not technician:
        raise ValueError("Tecnico non trovato.")

    if technician.get("role") != ROLE_TECHNICIAN:
        raise ValueError("L'utente indicato non ha ruolo technician.")

    if not technician.get("is_active"):
        raise ValueError("Il tecnico indicato non è attivo.")

    old_status = existing_request.get("status")
    old_assigned_to = existing_request.get("assigned_to")

    updated = assign_request_to_user(
        request_code=clean_request_code,
        technician_username=clean_technician_username,
        new_status=STATUS_ASSIGNED,
    )

    if not updated:
        raise RuntimeError("Richiesta non aggiornata.")

    create_activity_log(
        entity_type=ENTITY_SERVICE_REQUEST,
        entity_code=clean_request_code,
        action=ACTION_REQUEST_ASSIGNED,
        performed_by=clean_performed_by,
        details={
            "old_status": old_status,
            "new_status": STATUS_ASSIGNED,
            "old_assigned_to": old_assigned_to,
            "new_assigned_to": clean_technician_username,
        },
    )

    return True


def change_assigned_request_status(
    request_code: str,
    technician_username: str,
    new_status: str,
) -> bool:
    clean_request_code = normalize_text(request_code).upper()
    clean_technician_username = normalize_text(technician_username).lower()

    existing_request = find_request_by_code(clean_request_code)

    if not existing_request:
        raise ValueError("Richiesta non trovata.")

    if existing_request.get("assigned_to") != clean_technician_username:
        raise ValueError("Non puoi aggiornare una richiesta assegnata a un altro tecnico.")

    current_status = existing_request.get("status")

    if current_status == STATUS_COMPLETED:
        raise ValueError("La richiesta è già completata.")

    if current_status == STATUS_CANCELLED:
        raise ValueError("La richiesta è annullata e non può essere aggiornata.")

    allowed_next_statuses = VALID_TECHNICIAN_STATUS_TRANSITIONS.get(current_status, [])

    if new_status not in allowed_next_statuses:
        raise ValueError(
            f"Passaggio stato non consentito: {current_status} -> {new_status}."
        )

    updated = update_request_status(
        request_code=clean_request_code,
        new_status=new_status,
    )

    if not updated:
        raise RuntimeError("Stato richiesta non aggiornato.")

    create_activity_log(
        entity_type=ENTITY_SERVICE_REQUEST,
        entity_code=clean_request_code,
        action=ACTION_STATUS_CHANGED,
        performed_by=clean_technician_username,
        details={
            "old_status": current_status,
            "new_status": new_status,
        },
    )

    return True