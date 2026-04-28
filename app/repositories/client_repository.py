from datetime import datetime, timezone

from pymongo.errors import DuplicateKeyError, PyMongoError

from app.constants import COLLECTION_CLIENTS
from app.db.mongo_client import get_database


def get_clients_collection():
    db = get_database()
    return db[COLLECTION_CLIENTS]


def insert_client(client_document: dict) -> str:
    try:
        result = get_clients_collection().insert_one(client_document)
        return str(result.inserted_id)

    except DuplicateKeyError:
        raise ValueError("Codice cliente già esistente.")

    except PyMongoError as error:
        raise RuntimeError(f"Errore MongoDB durante creazione cliente: {error}") from error


def find_all_clients() -> list[dict]:
    try:
        return list(
            get_clients_collection()
            .find({})
            .sort("created_at", -1)
        )

    except PyMongoError as error:
        raise RuntimeError(f"Errore MongoDB durante lettura clienti: {error}") from error


def find_client_by_code(client_code: str) -> dict | None:
    try:
        return get_clients_collection().find_one({"client_code": client_code})

    except PyMongoError as error:
        raise RuntimeError(f"Errore MongoDB durante ricerca cliente: {error}") from error


def update_client_by_code(client_code: str, update_data: dict) -> bool:
    try:
        update_data["updated_at"] = datetime.now(timezone.utc)

        result = get_clients_collection().update_one(
            {"client_code": client_code},
            {"$set": update_data}
        )

        return result.modified_count == 1

    except PyMongoError as error:
        raise RuntimeError(f"Errore MongoDB durante modifica cliente: {error}") from error


def deactivate_client_by_code(client_code: str) -> bool:
    try:
        result = get_clients_collection().update_one(
            {"client_code": client_code},
            {
                "$set": {
                    "is_active": False,
                    "updated_at": datetime.now(timezone.utc),
                }
            }
        )

        return result.modified_count == 1

    except PyMongoError as error:
        raise RuntimeError(f"Errore MongoDB durante disattivazione cliente: {error}") from error