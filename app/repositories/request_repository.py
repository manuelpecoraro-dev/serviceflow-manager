from datetime import datetime, timezone

from pymongo.errors import DuplicateKeyError, PyMongoError

from app.constants import COLLECTION_SERVICE_REQUESTS, STATUS_NEW
from app.db.mongo_client import get_database


def get_requests_collection():
    db = get_database()
    return db[COLLECTION_SERVICE_REQUESTS]


def insert_request(request_document: dict) -> str:
    try:
        result = get_requests_collection().insert_one(request_document)
        return str(result.inserted_id)

    except DuplicateKeyError:
        raise ValueError("Codice richiesta già esistente.")

    except PyMongoError as error:
        raise RuntimeError(f"Errore MongoDB durante creazione richiesta: {error}") from error


def find_all_requests() -> list[dict]:
    try:
        return list(
            get_requests_collection()
            .find({})
            .sort("created_at", -1)
        )

    except PyMongoError as error:
        raise RuntimeError(f"Errore MongoDB durante lettura richieste: {error}") from error


def find_assignable_requests() -> list[dict]:
    try:
        return list(
            get_requests_collection()
            .find(
                {
                    "status": STATUS_NEW,
                    "assigned_to": None,
                }
            )
            .sort("created_at", -1)
        )

    except PyMongoError as error:
        raise RuntimeError(f"Errore MongoDB durante lettura richieste assegnabili: {error}") from error


def find_requests_by_assigned_user(username: str) -> list[dict]:
    try:
        return list(
            get_requests_collection()
            .find({"assigned_to": username})
            .sort("updated_at", -1)
        )

    except PyMongoError as error:
        raise RuntimeError(f"Errore MongoDB durante lettura richieste assegnate: {error}") from error


def find_request_by_code(request_code: str) -> dict | None:
    try:
        return get_requests_collection().find_one({"request_code": request_code})

    except PyMongoError as error:
        raise RuntimeError(f"Errore MongoDB durante ricerca richiesta: {error}") from error


def assign_request_to_user(
    request_code: str,
    technician_username: str,
    new_status: str,
) -> bool:
    try:
        result = get_requests_collection().update_one(
            {"request_code": request_code},
            {
                "$set": {
                    "assigned_to": technician_username,
                    "status": new_status,
                    "updated_at": datetime.now(timezone.utc),
                }
            }
        )

        return result.modified_count == 1

    except PyMongoError as error:
        raise RuntimeError(f"Errore MongoDB durante assegnazione richiesta: {error}") from error


def update_request_status(
    request_code: str,
    new_status: str,
) -> bool:
    try:
        result = get_requests_collection().update_one(
            {"request_code": request_code},
            {
                "$set": {
                    "status": new_status,
                    "updated_at": datetime.now(timezone.utc),
                }
            }
        )

        return result.modified_count == 1

    except PyMongoError as error:
        raise RuntimeError(f"Errore MongoDB durante aggiornamento stato richiesta: {error}") from error