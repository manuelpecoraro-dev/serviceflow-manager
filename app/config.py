import os
from dataclasses import dataclass

from dotenv import load_dotenv

from app.constants import DEFAULT_DATABASE_NAME, DEFAULT_MONGO_URI


load_dotenv()


@dataclass(frozen=True)
class Settings:
    mongo_uri: str = os.getenv("MONGO_URI", DEFAULT_MONGO_URI)
    database_name: str = os.getenv("DATABASE_NAME", DEFAULT_DATABASE_NAME)
    debug: bool = os.getenv("DEBUG", "False").lower() == "true"


settings = Settings()