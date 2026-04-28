from pymongo.errors import PyMongoError

from app.constants import (
    COLLECTION_ACTIVITY_LOGS,
    COLLECTION_CLIENTS,
    COLLECTION_SERVICE_REQUESTS,
    COLLECTION_USERS,
)
from app.db.mongo_client import get_database


def create_indexes():
    try:
        db = get_database()

        db[COLLECTION_USERS].create_index(
            "username",
            unique=True
        )

        db[COLLECTION_CLIENTS].create_index(
            "client_code",
            unique=True
        )

        db[COLLECTION_CLIENTS].create_index("name")

        db[COLLECTION_SERVICE_REQUESTS].create_index(
            "request_code",
            unique=True
        )

        db[COLLECTION_SERVICE_REQUESTS].create_index("client_code")
        db[COLLECTION_SERVICE_REQUESTS].create_index("status")
        db[COLLECTION_SERVICE_REQUESTS].create_index("priority")
        db[COLLECTION_SERVICE_REQUESTS].create_index("assigned_to")

        db[COLLECTION_ACTIVITY_LOGS].create_index("entity_type")
        db[COLLECTION_ACTIVITY_LOGS].create_index("entity_code")
        db[COLLECTION_ACTIVITY_LOGS].create_index("created_at")

        return True

    except PyMongoError:
        return False