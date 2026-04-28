from pymongo.errors import PyMongoError

from app.constants import COLLECTION_ACTIVITY_LOGS
from app.db.mongo_client import get_database


def get_activity_logs_collection():
    db = get_database()
    return db[COLLECTION_ACTIVITY_LOGS]


def insert_activity_log(activity_document: dict) -> str:
    try:
        result = get_activity_logs_collection().insert_one(activity_document)
        return str(result.inserted_id)

    except PyMongoError as error:
        raise RuntimeError(f"Errore MongoDB durante creazione activity log: {error}") from error


def find_logs_by_entity(entity_type: str, entity_code: str) -> list[dict]:
    try:
        return list(
            get_activity_logs_collection()
            .find(
                {
                    "entity_type": entity_type,
                    "entity_code": entity_code,
                }
            )
            .sort("created_at", 1)
        )

    except PyMongoError as error:
        raise RuntimeError(f"Errore MongoDB durante lettura activity logs: {error}") from error