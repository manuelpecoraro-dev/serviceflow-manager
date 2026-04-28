from app.constants import STATUS_COMPLETED, STATUS_IN_PROGRESS
from app.services.request_service import (
    change_assigned_request_status,
    get_assigned_requests_summary,
)
from app.utils.display import print_request_card, print_title


def list_my_requests(current_user: dict) -> list[dict]:
    print_title("I MIEI INTERVENTI ASSEGNATI")

    requests = get_assigned_requests_summary(current_user["username"])

    if not requests:
        print("Nessun intervento assegnato.")
        return []

    for index, request in enumerate(requests, start=1):
        print_request_card(request, index=index)

    return requests


def choose_request_to_update(current_user: dict) -> dict | None:
    requests = list_my_requests(current_user)

    if not requests:
        return None

    print("0. Annulla")
    print("-----------------------------------")

    choice = input("Seleziona intervento: ").strip()

    if choice == "0":
        return None

    if not choice.isdigit():
        print("Scelta non valida.")
        return None

    selected_index = int(choice) - 1

    if selected_index < 0 or selected_index >= len(requests):
        print("Scelta non valida.")
        return None

    return requests[selected_index]


def choose_new_status() -> str | None:
    print_title("SELEZIONA NUOVO STATO")
    print("1. IN_PROGRESS")
    print("2. COMPLETED")
    print("0. Annulla")
    print("-----------------------------------")

    choice = input("Nuovo stato: ").strip()

    if choice == "1":
        return STATUS_IN_PROGRESS

    if choice == "2":
        return STATUS_COMPLETED

    if choice == "0":
        return None

    print("Scelta stato non valida.")
    return None


def update_my_request_status_flow(current_user: dict):
    print_title("AGGIORNA STATO INTERVENTO")

    selected_request = choose_request_to_update(current_user)

    if not selected_request:
        print("Aggiornamento annullato.")
        return

    new_status = choose_new_status()

    if not new_status:
        print("Aggiornamento annullato.")
        return

    try:
        change_assigned_request_status(
            request_code=selected_request["request_code"],
            technician_username=current_user["username"],
            new_status=new_status,
        )

        print("-----------------------------------")
        print("Stato intervento aggiornato correttamente.")
        print(f"Richiesta: {selected_request['request_code']}")
        print(f"Nuovo stato: {new_status}")

    except ValueError as error:
        print("-----------------------------------")
        print(f"Errore: {error}")

    except RuntimeError as error:
        print("-----------------------------------")
        print(f"Errore tecnico: {error}")


def manage_assigned_requests_menu(current_user: dict):
    menu_running = True

    while menu_running:
        print("-----------------------------------")
        print("INTERVENTI ASSEGNATI")
        print("-----------------------------------")
        print("1. Visualizza i miei interventi")
        print("2. Aggiorna stato intervento")
        print("0. Torna al menu principale")
        print("-----------------------------------")

        choice = input("Seleziona opzione: ").strip()

        if choice == "1":
            list_my_requests(current_user)

        elif choice == "2":
            update_my_request_status_flow(current_user)

        elif choice == "0":
            menu_running = False

        else:
            print("Opzione non valida.")