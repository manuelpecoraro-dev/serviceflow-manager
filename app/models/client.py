from dataclasses import dataclass, field
from datetime import datetime, timezone


@dataclass
class Client:
    client_code: str
    name: str
    phone: str
    email: str
    address: str
    notes: str
    created_by: str
    is_active: bool = True
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def to_document(self) -> dict:
        return {
            "client_code": self.client_code,
            "name": self.name,
            "phone": self.phone,
            "email": self.email,
            "address": self.address,
            "notes": self.notes,
            "created_by": self.created_by,
            "is_active": self.is_active,
            "created_at": self.created_at,
        }