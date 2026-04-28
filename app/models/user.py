from dataclasses import dataclass, field
from datetime import datetime, timezone


@dataclass
class User:
    username: str
    password_hash: str
    role: str
    is_active: bool = True
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def to_document(self) -> dict:
        return {
            "username": self.username,
            "password_hash": self.password_hash,
            "role": self.role,
            "is_active": self.is_active,
            "created_at": self.created_at,
        }