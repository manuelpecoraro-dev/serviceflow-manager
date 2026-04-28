from datetime import datetime, timezone

from pymongo.errors import DuplicateKeyError, PyMongoError

from app.constants import COLLECTION_USERS
from app.db.mongo_client import get_database


def get_users_collection():
    db = get_database()
    return db[COLLECTION_USERS]


def insert_user(user_document: dict) -> str:
    try:
        result = get_users_collection().insert_one(user_document)
        return str(result.inserted_id)

    except DuplicateKeyError:
        raise ValueError("Username già esistente.")

    except PyMongoError as error:
        raise RuntimeError(f"Errore MongoDB durante la creazione utente: {error}") from error


def find_user_by_username(username: str) -> dict | None:
    try:
        return get_users_collection().find_one({"username": username})

    except PyMongoError as error:
        raise RuntimeError(f"Errore MongoDB durante la ricerca utente: {error}") from error


def find_all_users() -> list[dict]:
    try:
        return list(
            get_users_collection()
            .find({}, {"password_hash": 0})
            .sort("username", 1)
        )

    except PyMongoError as error:
        raise RuntimeError(f"Errore MongoDB durante lettura utenti: {error}") from error


def find_users_by_role(role: str) -> list[dict]:
    try:
        return list(
            get_users_collection()
            .find(
                {"role": role, "is_active": True},
                {"password_hash": 0}
            )
            .sort("username", 1)
        )

    except PyMongoError as error:
        raise RuntimeError(f"Errore MongoDB durante lettura utenti per ruolo: {error}") from error


def update_user_password_hash(username: str, new_password_hash: str) -> bool:
    try:
        result = get_users_collection().update_one(
            {"username": username},
            {
                "$set": {
                    "password_hash": new_password_hash,
                    "updated_at": datetime.now(timezone.utc),
                }
            }
        )

        return result.modified_count == 1

    except PyMongoError as error:
        raise RuntimeError(f"Errore MongoDB durante aggiornamento password: {error}") from error


def deactivate_user_by_username(username: str) -> bool:
    try:
        result = get_users_collection().update_one(
            {"username": username},
            {
                "$set": {
                    "is_active": False,
                    "updated_at": datetime.now(timezone.utc),
                }
            }
        )

        return result.modified_count == 1

    except PyMongoError as error:
        raise RuntimeError(f"Errore MongoDB durante disattivazione utente: {error}") from error