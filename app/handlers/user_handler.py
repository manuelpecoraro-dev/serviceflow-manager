from app.utils.password_input import input_password

from app.constants import ROLE_ADMIN, ROLE_OPERATOR, ROLE_TECHNICIAN
from app.services.user_service import (
    create_user,
    deactivate_user,
    get_users_summary,
)
from app.utils.display import print_title, print_user_card


def choose_role() -> str | None:
    print_title("SELEZIONA RUOLO UTENTE")
    print("1. Admin")
    print("2. Operator")
    print("3. Technician")
    print("0. Annulla")
    print("-----------------------------------")

    choice = input("Ruolo: ").strip()

    if choice == "1":
        return ROLE_ADMIN

    if choice == "2":
        return ROLE_OPERATOR

    if choice == "3":
        return ROLE_TECHNICIAN

    if choice == "0":
        return None

    print("Scelta ruolo non valida.")
    return None


def create_user_flow():
    print_title("CREAZIONE NUOVO UTENTE")

    username = input("Username nuovo utente: ").strip()

    role = choose_role()

    if not role:
        print("Creazione utente annullata.")
        return

    password = input_password("Password nuovo utente: ")
    confirm_password = input_password("Conferma password: ")

    if password != confirm_password:
        print("-----------------------------------")
        print("Errore: le password non coincidono.")
        return

    try:
        user_id = create_user(
            username=username,
            plain_password=password,
            role=role,
        )

        print("-----------------------------------")
        print("Utente creato correttamente.")
        print(f"Username: {username.lower()}")
        print(f"Ruolo: {role}")
        print(f"ID MongoDB: {user_id}")

    except ValueError as error:
        print("-----------------------------------")
        print(f"Errore: {error}")

    except RuntimeError as error:
        print("-----------------------------------")
        print(f"Errore tecnico: {error}")


def list_users_flow() -> list[dict]:
    print_title("LISTA UTENTI")

    try:
        users = get_users_summary()

        if not users:
            print("Nessun utente trovato.")
            return []

        for index, user in enumerate(users, start=1):
            print_user_card(user, index=index)

        return users

    except RuntimeError as error:
        print(f"Errore tecnico: {error}")
        return []


def choose_user_from_list() -> dict | None:
    users = list_users_flow()

    if not users:
        return None

    print("0. Annulla")
    print("-----------------------------------")

    choice = input("Seleziona utente: ").strip()

    if choice == "0":
        return None

    if not choice.isdigit():
        print("Scelta non valida.")
        return None

    selected_index = int(choice) - 1

    if selected_index < 0 or selected_index >= len(users):
        print("Scelta non valida.")
        return None

    return users[selected_index]


def deactivate_user_flow(current_user: dict):
    print_title("DISATTIVA UTENTE")

    selected_user = choose_user_from_list()

    if not selected_user:
        print("Disattivazione annullata.")
        return

    if not selected_user.get("is_active"):
        print("Utente già disattivato.")
        return

    print(f"Stai per disattivare l'utente: {selected_user['username']}")
    confirm = input("Confermi? Scrivi SI per confermare: ").strip().upper()

    if confirm != "SI":
        print("Disattivazione annullata.")
        return

    try:
        deactivate_user(
            username=selected_user["username"],
            current_admin_username=current_user["username"],
        )

        print("-----------------------------------")
        print("Utente disattivato correttamente.")
        print(f"Username: {selected_user['username']}")

    except ValueError as error:
        print("-----------------------------------")
        print(f"Errore: {error}")

    except RuntimeError as error:
        print("-----------------------------------")
        print(f"Errore tecnico: {error}")


def manage_users_menu(current_user: dict):
    menu_running = True

    while menu_running:
        print("-----------------------------------")
        print("GESTIONE UTENTI")
        print("-----------------------------------")
        print("1. Crea nuovo utente")
        print("2. Visualizza utenti")
        print("3. Disattiva utente")
        print("0. Torna al menu principale")
        print("-----------------------------------")

        choice = input("Seleziona opzione: ").strip()

        if choice == "1":
            create_user_flow()

        elif choice == "2":
            list_users_flow()

        elif choice == "3":
            deactivate_user_flow(current_user)

        elif choice == "0":
            menu_running = False

        else:
            print("Opzione non valida.")