from uuid import uuid4

from app.constants import (
    CLIENT_CODE_PREFIX,
    CLIENT_CODE_SUFFIX_LENGTH,
    CLIENT_NAME_MIN_LENGTH,
)
from app.models.client import Client
from app.repositories.client_repository import (
    deactivate_client_by_code,
    find_all_clients,
    find_client_by_code,
    insert_client,
    update_client_by_code,
)
from app.utils.validators import (
    clean_labeled_input,
    has_min_length,
    is_valid_email,
    is_valid_phone,
)


def generate_client_code() -> str:
    random_suffix = uuid4().hex[:CLIENT_CODE_SUFFIX_LENGTH].upper()
    return f"{CLIENT_CODE_PREFIX}-{random_suffix}"


def normalize_text(value: str) -> str:
    return clean_labeled_input(value)


def normalize_client_code(client_code: str) -> str:
    return normalize_text(client_code).upper()


def validate_client_name(name: str) -> bool:
    return has_min_length(name, CLIENT_NAME_MIN_LENGTH)


def build_safe_client_data(client_document: dict) -> dict:
    return {
        "id": str(client_document.get("_id")),
        "client_code": client_document.get("client_code"),
        "name": client_document.get("name"),
        "phone": client_document.get("phone"),
        "email": client_document.get("email"),
        "address": client_document.get("address"),
        "notes": client_document.get("notes"),
        "created_by": client_document.get("created_by"),
        "is_active": client_document.get("is_active"),
        "created_at": client_document.get("created_at"),
        "updated_at": client_document.get("updated_at"),
    }


def create_client(
    name: str,
    phone: str,
    email: str,
    address: str,
    notes: str,
    created_by: str,
) -> str:
    clean_name = normalize_text(name)
    clean_phone = normalize_text(phone)
    clean_email = normalize_text(email).lower()
    clean_address = normalize_text(address)
    clean_notes = normalize_text(notes)

    if not validate_client_name(clean_name):
        raise ValueError(
            f"Il nome cliente deve contenere almeno {CLIENT_NAME_MIN_LENGTH} caratteri."
        )

    if not is_valid_phone(clean_phone):
        raise ValueError("Telefono non valido. Inserisci almeno 6 cifre.")

    if not is_valid_email(clean_email):
        raise ValueError("Email non valida. Esempio valido: nome@email.it")

    client_code = generate_client_code()

    existing_client = find_client_by_code(client_code)

    if existing_client:
        raise ValueError("Codice cliente già esistente. Riprova.")

    client = Client(
        client_code=client_code,
        name=clean_name,
        phone=clean_phone,
        email=clean_email,
        address=clean_address,
        notes=clean_notes,
        created_by=created_by,
    )

    return insert_client(client.to_document())


def get_clients_summary() -> list[dict]:
    clients = find_all_clients()

    return [
        build_safe_client_data(client)
        for client in clients
    ]


def update_client(
    client_code: str,
    name: str,
    phone: str,
    email: str,
    address: str,
    notes: str,
) -> bool:
    clean_client_code = normalize_client_code(client_code)
    clean_name = normalize_text(name)
    clean_phone = normalize_text(phone)
    clean_email = normalize_text(email).lower()
    clean_address = normalize_text(address)
    clean_notes = normalize_text(notes)

    existing_client = find_client_by_code(clean_client_code)

    if not existing_client:
        raise ValueError("Cliente non trovato.")

    if not validate_client_name(clean_name):
        raise ValueError(
            f"Il nome cliente deve contenere almeno {CLIENT_NAME_MIN_LENGTH} caratteri."
        )

    if not is_valid_phone(clean_phone):
        raise ValueError("Telefono non valido. Inserisci almeno 6 cifre.")

    if not is_valid_email(clean_email):
        raise ValueError("Email non valida. Esempio valido: nome@email.it")

    update_data = {
        "name": clean_name,
        "phone": clean_phone,
        "email": clean_email,
        "address": clean_address,
        "notes": clean_notes,
    }

    updated = update_client_by_code(
        client_code=clean_client_code,
        update_data=update_data,
    )

    if not updated:
        raise RuntimeError("Cliente non modificato.")

    return True


def deactivate_client(client_code: str) -> bool:
    clean_client_code = normalize_client_code(client_code)

    existing_client = find_client_by_code(clean_client_code)

    if not existing_client:
        raise ValueError("Cliente non trovato.")

    if not existing_client.get("is_active"):
        raise ValueError("Cliente già disattivato.")

    deactivated = deactivate_client_by_code(clean_client_code)

    if not deactivated:
        raise RuntimeError("Cliente non disattivato.")

    return True