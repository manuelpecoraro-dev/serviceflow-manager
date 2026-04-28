from pymongo import MongoClient
from pymongo.errors import PyMongoError

from app.config import settings
from app.constants import DB_CONNECTION_TIMEOUT_MS


def get_mongo_client():
    return MongoClient(
        settings.mongo_uri,
        serverSelectionTimeoutMS=DB_CONNECTION_TIMEOUT_MS
    )


def get_database():
    client = get_mongo_client()
    return client[settings.database_name]


def check_database_connection():
    try:
        client = get_mongo_client()
        client.admin.command("ping")
        return True
    except PyMongoError:
        return False