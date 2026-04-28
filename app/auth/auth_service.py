from app.auth.password_utils import verify_password
from app.repositories.user_repository import find_user_by_username
from app.services.user_service import normalize_username


def build_safe_user_data(user_document: dict) -> dict:
    return {
        "id": str(user_document.get("_id")),
        "username": user_document.get("username"),
        "role": user_document.get("role"),
        "is_active": user_document.get("is_active"),
    }


def authenticate_user(username: str, plain_password: str) -> dict | None:
    normalized_username = normalize_username(username)

    user_document = find_user_by_username(normalized_username)

    if not user_document:
        return None

    if not user_document.get("is_active"):
        return None

    password_hash = user_document.get("password_hash")

    if not verify_password(plain_password, password_hash):
        return None

    return build_safe_user_data(user_document)