from dataclasses import dataclass, field
from datetime import datetime, timezone


@dataclass
class ActivityLog:
    entity_type: str
    entity_code: str
    action: str
    performed_by: str
    details: dict
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def to_document(self) -> dict:
        return {
            "entity_type": self.entity_type,
            "entity_code": self.entity_code,
            "action": self.action,
            "performed_by": self.performed_by,
            "details": self.details,
            "created_at": self.created_at,
        }