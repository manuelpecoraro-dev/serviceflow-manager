from app.constants import (
    PERMISSION_MANAGE_CLIENTS,
    PERMISSION_MANAGE_SERVICE_REQUESTS,
    PERMISSION_MANAGE_USERS,
    PERMISSION_VIEW_ASSIGNED_REQUESTS,
    PERMISSION_VIEW_REPORTS,
    ROLE_ADMIN,
    ROLE_OPERATOR,
    ROLE_TECHNICIAN,
)


ROLE_PERMISSIONS = {
    ROLE_ADMIN: [
        PERMISSION_MANAGE_USERS,
        PERMISSION_MANAGE_CLIENTS,
        PERMISSION_MANAGE_SERVICE_REQUESTS,
        PERMISSION_VIEW_ASSIGNED_REQUESTS,
        PERMISSION_VIEW_REPORTS,
    ],
    ROLE_OPERATOR: [
        PERMISSION_MANAGE_CLIENTS,
        PERMISSION_MANAGE_SERVICE_REQUESTS,
    ],
    ROLE_TECHNICIAN: [
        PERMISSION_VIEW_ASSIGNED_REQUESTS,
    ],
}


def get_permissions_for_role(role: str) -> list[str]:
    return ROLE_PERMISSIONS.get(role, [])


def has_permission(role: str, permission: str) -> bool:
    return permission in get_permissions_for_role(role)