from dataclasses import dataclass, field
from datetime import datetime, timezone


@dataclass
class ServiceRequest:
    request_code: str
    client_code: str
    title: str
    description: str
    priority: str
    status: str
    created_by: str
    assigned_to: str | None = None
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def to_document(self) -> dict:
        return {
            "request_code": self.request_code,
            "client_code": self.client_code,
            "title": self.title,
            "description": self.description,
            "priority": self.priority,
            "status": self.status,
            "created_by": self.created_by,
            "assigned_to": self.assigned_to,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }