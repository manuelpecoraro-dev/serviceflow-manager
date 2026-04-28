from app.handlers.report_handler import manage_reports_menu
from app.handlers.technician_handler import manage_assigned_requests_menu
from app.handlers.request_handler import manage_requests_menu
from app.handlers.user_handler import manage_users_menu
from app.handlers.client_handler import manage_clients_menu
from app.auth.auth_service import authenticate_user
from app.auth.permissions import has_permission
from app.config import settings
from app.constants import (
    APP_NAME,
    APP_VERSION,
    MENU_EXIT,
    MENU_MANAGE_CLIENTS,
    MENU_MANAGE_SERVICE_REQUESTS,
    MENU_MANAGE_USERS,
    MENU_VIEW_ASSIGNED_REQUESTS,
    MENU_VIEW_REPORTS,
    PERMISSION_MANAGE_CLIENTS,
    PERMISSION_MANAGE_SERVICE_REQUESTS,
    PERMISSION_MANAGE_USERS,
    PERMISSION_VIEW_ASSIGNED_REQUESTS,
    PERMISSION_VIEW_REPORTS,
)
from app.db.indexes import create_indexes
from app.db.mongo_client import check_database_connection
from app.utils.password_input import input_password


def show_startup_info():
    print("===================================")
    print(f"   {APP_NAME} v{APP_VERSION}")
    print("===================================")
    print("Applicazione avviata correttamente.")
    print(f"Database configurato: {settings.database_name}")

    if settings.debug:
        print("Modalità DEBUG attiva.")

    print("-----------------------------------")


def check_system_status() -> bool:
    if check_database_connection():
        print("Connessione MongoDB: OK")

        if create_indexes():
            print("Indici database: OK")
        else:
            print("Indici database: ERRORE")
            return False

        print("-----------------------------------")
        return True

    print("Connessione MongoDB: NON disponibile")
    print("Controlla che MongoDB sia installato e avviato.")
    return False


def login_flow() -> dict | None:
    print("LOGIN")
    print("-----------------------------------")

    username = input("Username: ")
    password = input_password("Password: ")

    user = authenticate_user(username, password)

    if not user:
        print("-----------------------------------")
        print("Login fallito. Username o password non validi.")
        return None

    print("-----------------------------------")
    print(f"Login effettuato correttamente. Benvenuto {user['username']}!")
    print(f"Ruolo utente: {user['role']}")

    return user


def show_main_menu(current_user: dict) -> str:
    role = current_user["role"]

    print("-----------------------------------")
    print("MENU PRINCIPALE")
    print("-----------------------------------")

    if has_permission(role, PERMISSION_MANAGE_USERS):
        print(f"{MENU_MANAGE_USERS}. Gestione utenti")

    if has_permission(role, PERMISSION_MANAGE_CLIENTS):
        print(f"{MENU_MANAGE_CLIENTS}. Gestione clienti")

    if has_permission(role, PERMISSION_MANAGE_SERVICE_REQUESTS):
        print(f"{MENU_MANAGE_SERVICE_REQUESTS}. Gestione richieste intervento")

    if has_permission(role, PERMISSION_VIEW_ASSIGNED_REQUESTS):
        print(f"{MENU_VIEW_ASSIGNED_REQUESTS}. Visualizza interventi assegnati")

    if has_permission(role, PERMISSION_VIEW_REPORTS):
        print(f"{MENU_VIEW_REPORTS}. Report")

    print(f"{MENU_EXIT}. Esci")
    print("-----------------------------------")

    return input("Seleziona opzione: ").strip()


def handle_menu_choice(current_user: dict, choice: str) -> bool:
    role = current_user["role"]

    if choice == MENU_EXIT:
        print("Chiusura applicazione.")
        return False

    if choice == MENU_MANAGE_USERS:
        if not has_permission(role, PERMISSION_MANAGE_USERS):
            print("Permesso negato: non puoi gestire gli utenti.")
            return True

        manage_users_menu(current_user)
        return True

    if choice == MENU_MANAGE_CLIENTS:
        if not has_permission(role, PERMISSION_MANAGE_CLIENTS):
            print("Permesso negato: non puoi gestire i clienti.")
            return True

        manage_clients_menu(current_user)
        return True

    if choice == MENU_MANAGE_SERVICE_REQUESTS:
        if not has_permission(role, PERMISSION_MANAGE_SERVICE_REQUESTS):
            print("Permesso negato: non puoi gestire le richieste.")
            return True

        manage_requests_menu(current_user)
        return True

    if choice == MENU_VIEW_ASSIGNED_REQUESTS:
        if not has_permission(role, PERMISSION_VIEW_ASSIGNED_REQUESTS):
            print("Permesso negato: non puoi visualizzare interventi assegnati.")
            return True

        manage_assigned_requests_menu(current_user)
        return True

    if choice == MENU_VIEW_REPORTS:
        if not has_permission(role, PERMISSION_VIEW_REPORTS):
            print("Permesso negato: non puoi visualizzare i report.")
            return True

        manage_reports_menu()
        return True

    print("Opzione non valida.")
    return True


def start_app():
    show_startup_info()

    system_ready = check_system_status()

    if not system_ready:
        return

    current_user = login_flow()

    if not current_user:
        return

    app_running = True

    while app_running:
        choice = show_main_menu(current_user)
        app_running = handle_menu_choice(current_user, choice)