from app.auth.permissions import has_permission
from app.constants import (
    PERMISSION_MANAGE_CLIENTS,
    PERMISSION_MANAGE_SERVICE_REQUESTS,
    PERMISSION_MANAGE_USERS,
    PERMISSION_VIEW_ASSIGNED_REQUESTS,
    PERMISSION_VIEW_REPORTS,
)


def test_admin_can_manage_users():
    assert has_permission("admin", PERMISSION_MANAGE_USERS) is True


def test_operator_cannot_manage_users():
    assert has_permission("operator", PERMISSION_MANAGE_USERS) is False


def test_operator_can_manage_clients():
    assert has_permission("operator", PERMISSION_MANAGE_CLIENTS) is True


def test_operator_can_manage_service_requests():
    assert has_permission("operator", PERMISSION_MANAGE_SERVICE_REQUESTS) is True


def test_technician_can_view_assigned_requests():
    assert has_permission("technician", PERMISSION_VIEW_ASSIGNED_REQUESTS) is True


def test_technician_cannot_view_reports():
    assert has_permission("technician", PERMISSION_VIEW_REPORTS) is False