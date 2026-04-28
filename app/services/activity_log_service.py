from app.models.activity_log import ActivityLog
from app.repositories.activity_repository import (
    find_logs_by_entity,
    insert_activity_log,
)


def create_activity_log(
    entity_type: str,
    entity_code: str,
    action: str,
    performed_by: str,
    details: dict | None = None,
) -> str:
    activity_log = ActivityLog(
        entity_type=entity_type,
        entity_code=entity_code,
        action=action,
        performed_by=performed_by,
        details=details or {},
    )

    return insert_activity_log(activity_log.to_document())


def get_activity_logs_for_entity(entity_type: str, entity_code: str) -> list[dict]:
    return find_logs_by_entity(
        entity_type=entity_type,
        entity_code=entity_code,
    )