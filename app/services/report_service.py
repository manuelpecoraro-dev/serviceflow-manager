from collections import Counter

from app.constants import (
    STATUS_ASSIGNED,
    STATUS_CANCELLED,
    STATUS_COMPLETED,
    STATUS_IN_PROGRESS,
    STATUS_NEW,
    VALID_PRIORITIES,
)
from app.repositories.client_repository import find_all_clients
from app.repositories.request_repository import find_all_requests
from app.repositories.user_repository import find_all_users


OPEN_STATUSES = [
    STATUS_NEW,
    STATUS_ASSIGNED,
    STATUS_IN_PROGRESS,
]

ALL_STATUSES = [
    STATUS_NEW,
    STATUS_ASSIGNED,
    STATUS_IN_PROGRESS,
    STATUS_COMPLETED,
    STATUS_CANCELLED,
]


def calculate_percentage(part: int, total: int) -> float:
    if total == 0:
        return 0.0

    return round((part / total) * 100, 2)


def count_clients_by_activity(clients: list[dict]) -> dict:
    total_clients = len(clients)

    active_clients = sum(
        1 for client in clients
        if client.get("is_active") is True
    )

    inactive_clients = total_clients - active_clients

    return {
        "total_clients": total_clients,
        "active_clients": active_clients,
        "inactive_clients": inactive_clients,
    }


def count_requests_by_status(requests: list[dict]) -> dict:
    status_counter = Counter(
        request.get("status")
        for request in requests
    )

    return {
        status: status_counter.get(status, 0)
        for status in ALL_STATUSES
    }


def count_requests_by_priority(requests: list[dict]) -> dict:
    priority_counter = Counter(
        request.get("priority")
        for request in requests
    )

    return {
        priority: priority_counter.get(priority, 0)
        for priority in VALID_PRIORITIES
    }


def count_open_requests_by_priority(requests: list[dict]) -> dict:
    priority_counter = Counter()

    for request in requests:
        status = request.get("status")
        priority = request.get("priority")

        if status in OPEN_STATUSES:
            priority_counter[priority] += 1

    return {
        priority: priority_counter.get(priority, 0)
        for priority in VALID_PRIORITIES
    }


def count_open_workload_by_technician(requests: list[dict]) -> dict:
    workload_counter = Counter()

    for request in requests:
        assigned_to = request.get("assigned_to")
        status = request.get("status")

        if assigned_to and status in OPEN_STATUSES:
            workload_counter[assigned_to] += 1

    return dict(workload_counter)


def count_open_workload_on_inactive_technicians(
    requests: list[dict],
    users: list[dict],
) -> dict:
    users_activity = {
        user.get("username"): user.get("is_active")
        for user in users
    }

    inactive_workload_counter = Counter()

    for request in requests:
        assigned_to = request.get("assigned_to")
        status = request.get("status")

        if not assigned_to:
            continue

        if status not in OPEN_STATUSES:
            continue

        technician_is_active = users_activity.get(assigned_to)

        if technician_is_active is not True:
            inactive_workload_counter[assigned_to] += 1

    return dict(inactive_workload_counter)


def find_top_assigned_technician(requests: list[dict]) -> dict | None:
    technician_counter = Counter()

    for request in requests:
        assigned_to = request.get("assigned_to")

        if assigned_to:
            technician_counter[assigned_to] += 1

    if not technician_counter:
        return None

    technician, total = technician_counter.most_common(1)[0]

    return {
        "technician": technician,
        "total_assigned_requests": total,
    }


def build_advanced_report() -> dict:
    clients = find_all_clients()
    requests = find_all_requests()
    users = find_all_users()

    client_stats = count_clients_by_activity(clients)
    status_stats = count_requests_by_status(requests)
    priority_stats = count_requests_by_priority(requests)
    open_priority_stats = count_open_requests_by_priority(requests)
    open_workload = count_open_workload_by_technician(requests)

    inactive_technician_workload = count_open_workload_on_inactive_technicians(
        requests=requests,
        users=users,
    )

    top_technician = find_top_assigned_technician(requests)

    total_requests = len(requests)
    completed_requests = status_stats.get(STATUS_COMPLETED, 0)
    cancelled_requests = status_stats.get(STATUS_CANCELLED, 0)

    open_requests = sum(
        status_stats.get(status, 0)
        for status in OPEN_STATUSES
    )

    completion_rate = calculate_percentage(
        completed_requests,
        total_requests,
    )

    return {
        "clients": client_stats,
        "requests": {
            "total_requests": total_requests,
            "open_requests": open_requests,
            "completed_requests": completed_requests,
            "cancelled_requests": cancelled_requests,
            "completion_rate": completion_rate,
        },
        "requests_by_status": status_stats,
        "requests_by_priority": priority_stats,
        "open_requests_by_priority": open_priority_stats,
        "open_workload_by_technician": open_workload,
        "inactive_technician_workload": inactive_technician_workload,
        "top_technician": top_technician,
    }