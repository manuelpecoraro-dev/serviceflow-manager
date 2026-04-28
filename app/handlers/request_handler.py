from app.constants import (
    ENTITY_SERVICE_REQUEST,
    PRIORITY_HIGH,
    PRIORITY_LOW,
    PRIORITY_MEDIUM,
    PRIORITY_URGENT,
)
from app.services.activity_log_service import get_activity_logs_for_entity
from app.services.request_service import (
    assign_request,
    create_service_request,
    get_assignable_requests_summary,
    get_requests_summary,
)
from app.services.user_service import get_active_technicians_summary
from app.utils.display import (
    print_activity_log_card,
    print_request_card,
    print_title,
    print_user_card,
)


def choose_priority() -> str | None:
    print_title("SELEZIONA PRIORITÀ")
    print("1. LOW")
    print("2. MEDIUM")
    print("3. HIGH")
    print("4. URGENT")
    print("0. Annulla")
    print("-----------------------------------")

    choice = input("Priorità: ").strip()

    if choice == "1":
        return PRIORITY_LOW

    if choice == "2":
        return PRIORITY_MEDIUM

    if choice == "3":
        return PRIORITY_HIGH

    if choice == "4":
        return PRIORITY_URGENT

    if choice == "0":
        return None

    print("Scelta priorità non valida.")
    return None


def create_request_flow(current_user: dict):
    print_title("CREAZIONE NUOVA RICHIESTA INTERVENTO")

    client_code = input("Codice cliente: ").strip()
    title = input("Titolo richiesta: ").strip()
    description = input("Descrizione problema: ").strip()

    priority = choose_priority()

    if not priority:
        print("Creazione richiesta annullata.")
        return

    try:
        request_id = create_service_request(
            client_code=client_code,
            title=title,
            description=description,
            priority=priority,
            created_by=current_user["username"],
        )

        print("-----------------------------------")
        print("Richiesta intervento creata correttamente.")
        print(f"ID MongoDB: {request_id}")

    except ValueError as error:
        print("-----------------------------------")
        print(f"Errore: {error}")

    except RuntimeError as error:
        print("-----------------------------------")
        print(f"Errore tecnico: {error}")


def choose_request_from_list() -> dict | None:
    requests = get_assignable_requests_summary()

    if not requests:
        print("Nessuna richiesta disponibile per assegnazione.")
        return None

    print_title("RICHIESTE NON ASSEGNATE")

    for index, request in enumerate(requests, start=1):
        print_request_card(request, index=index)

    print("0. Annulla")
    print("-----------------------------------")

    choice = input("Seleziona richiesta: ").strip()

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


def choose_technician_from_list() -> dict | None:
    technicians = get_active_technicians_summary()

    if not technicians:
        print("Nessun tecnico attivo disponibile.")
        return None

    print_title("TECNICI DISPONIBILI")

    for index, technician in enumerate(technicians, start=1):
        print_user_card(technician, index=index)

    print("0. Annulla")
    print("-----------------------------------")

    choice = input("Seleziona tecnico: ").strip()

    if choice == "0":
        return None

    if not choice.isdigit():
        print("Scelta non valida.")
        return None

    selected_index = int(choice) - 1

    if selected_index < 0 or selected_index >= len(technicians):
        print("Scelta non valida.")
        return None

    return technicians[selected_index]


def assign_request_flow(current_user: dict):
    print_title("ASSEGNA RICHIESTA A TECNICO")

    try:
        selected_request = choose_request_from_list()

        if not selected_request:
            print("Assegnazione annullata.")
            return

        selected_technician = choose_technician_from_list()

        if not selected_technician:
            print("Assegnazione annullata.")
            return

        assign_request(
            request_code=selected_request["request_code"],
            technician_username=selected_technician["username"],
            performed_by=current_user["username"],
        )

        print("-----------------------------------")
        print("Richiesta assegnata correttamente.")
        print(f"Richiesta: {selected_request['request_code']}")
        print(f"Tecnico: {selected_technician['username']}")

    except ValueError as error:
        print("-----------------------------------")
        print(f"Errore: {error}")

    except RuntimeError as error:
        print("-----------------------------------")
        print(f"Errore tecnico: {error}")


def list_requests_flow():
    print_title("LISTA RICHIESTE INTERVENTO")

    try:
        requests = get_requests_summary()

        if not requests:
            print("Nessuna richiesta trovata.")
            return

        for index, request in enumerate(requests, start=1):
            print_request_card(request, index=index)

    except RuntimeError as error:
        print(f"Errore tecnico: {error}")


def view_request_history_flow():
    print_title("STORICO RICHIESTA")

    request_code = input("Codice richiesta: ").strip().upper()

    if not request_code:
        print("Codice richiesta obbligatorio.")
        return

    try:
        logs = get_activity_logs_for_entity(
            entity_type=ENTITY_SERVICE_REQUEST,
            entity_code=request_code,
        )

        if not logs:
            print("Nessuno storico trovato per questa richiesta.")
            return

        for index, log in enumerate(logs, start=1):
            print_activity_log_card(log, index=index)

    except RuntimeError as error:
        print(f"Errore tecnico: {error}")


def manage_requests_menu(current_user: dict):
    menu_running = True

    while menu_running:
        print("-----------------------------------")
        print("GESTIONE RICHIESTE INTERVENTO")
        print("-----------------------------------")
        print("1. Crea nuova richiesta")
        print("2. Visualizza richieste")
        print("3. Assegna richiesta a tecnico")
        print("4. Visualizza storico richiesta")
        print("0. Torna al menu principale")
        print("-----------------------------------")

        choice = input("Seleziona opzione: ").strip()

        if choice == "1":
            create_request_flow(current_user)

        elif choice == "2":
            list_requests_flow()

        elif choice == "3":
            assign_request_flow(current_user)

        elif choice == "4":
            view_request_history_flow()

        elif choice == "0":
            menu_running = False

        else:
            print("Opzione non valida.")