from app.constants import (
    STATUS_ASSIGNED,
    STATUS_COMPLETED,
    STATUS_IN_PROGRESS,
    VALID_TECHNICIAN_STATUS_TRANSITIONS,
)


def test_assigned_can_only_go_to_in_progress():
    allowed_statuses = VALID_TECHNICIAN_STATUS_TRANSITIONS[STATUS_ASSIGNED]

    assert STATUS_IN_PROGRESS in allowed_statuses
    assert STATUS_COMPLETED not in allowed_statuses


def test_in_progress_can_go_to_completed():
    allowed_statuses = VALID_TECHNICIAN_STATUS_TRANSITIONS[STATUS_IN_PROGRESS]

    assert STATUS_COMPLETED in allowed_statuses


def test_completed_has_no_next_status_for_technician():
    allowed_statuses = VALID_TECHNICIAN_STATUS_TRANSITIONS.get(STATUS_COMPLETED, [])

    assert allowed_statuses == []