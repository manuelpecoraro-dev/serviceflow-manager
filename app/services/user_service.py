from app.auth.password_utils import hash_password
from app.constants import ROLE_ADMIN, ROLE_TECHNICIAN, VALID_ROLES
from app.models.user import User
from app.repositories.user_repository import (
    deactivate_user_by_username,
    find_all_users,
    find_user_by_username,
    find_users_by_role,
    insert_user,
    update_user_password_hash,
)


def normalize_username(username: str) -> str:
    return username.strip().lower()


def validate_username(username: str) -> bool:
    return bool(username and username.strip())


def validate_role(role: str) -> bool:
    return role in VALID_ROLES


def build_safe_user_data(user_document: dict) -> dict:
    return {
        "id": str(user_document.get("_id")),
        "username": user_document.get("username"),
        "role": user_document.get("role"),
        "is_active": user_document.get("is_active"),
        "created_at": user_document.get("created_at"),
    }


def create_user(username: str, plain_password: str, role: str) -> str:
    normalized_username = normalize_username(username)

    if not validate_username(normalized_username):
        raise ValueError("Username non valido.")

    if not validate_role(role):
        raise ValueError(f"Ruolo non valido: {role}")

    existing_user = find_user_by_username(normalized_username)

    if existing_user:
        raise ValueError("Username già esistente.")

    password_hash = hash_password(plain_password)

    user = User(
        username=normalized_username,
        password_hash=password_hash,
        role=role,
    )

    return insert_user(user.to_document())


def get_users_summary() -> list[dict]:
    users = find_all_users()

    return [
        build_safe_user_data(user)
        for user in users
    ]


def get_active_technicians_summary() -> list[dict]:
    technicians = find_users_by_role(ROLE_TECHNICIAN)

    return [
        build_safe_user_data(technician)
        for technician in technicians
    ]


def reset_user_password(username: str, new_plain_password: str) -> bool:
    normalized_username = normalize_username(username)

    existing_user = find_user_by_username(normalized_username)

    if not existing_user:
        raise ValueError("Utente non trovato.")

    new_password_hash = hash_password(new_plain_password)

    updated = update_user_password_hash(
        username=normalized_username,
        new_password_hash=new_password_hash,
    )

    if not updated:
        raise RuntimeError("Password non aggiornata.")

    return True


def deactivate_user(username: str, current_admin_username: str) -> bool:
    normalized_username = normalize_username(username)
    normalized_admin_username = normalize_username(current_admin_username)

    existing_user = find_user_by_username(normalized_username)

    if not existing_user:
        raise ValueError("Utente non trovato.")

    if not existing_user.get("is_active"):
        raise ValueError("Utente già disattivato.")

    if existing_user.get("role") == ROLE_ADMIN:
        raise ValueError("Non puoi disattivare un utente admin.")

    if normalized_username == normalized_admin_username:
        raise ValueError("Non puoi disattivare il tuo stesso utente.")

    deactivated = deactivate_user_by_username(normalized_username)

    if not deactivated:
        raise RuntimeError("Utente non disattivato.")

    return True