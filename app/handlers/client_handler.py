from app.services.client_service import (
    create_client,
    deactivate_client,
    get_clients_summary,
    update_client,
)
from app.utils.display import print_client_card, print_title


def create_client_flow(current_user: dict):
    print_title("CREAZIONE NUOVO CLIENTE")

    name = input("Nome cliente / azienda: ").strip()
    phone = input("Telefono: ").strip()
    email = input("Email: ").strip()
    address = input("Indirizzo: ").strip()
    notes = input("Note: ").strip()

    try:
        client_id = create_client(
            name=name,
            phone=phone,
            email=email,
            address=address,
            notes=notes,
            created_by=current_user["username"],
        )

        print("-----------------------------------")
        print("Cliente creato correttamente.")
        print(f"ID MongoDB: {client_id}")

    except ValueError as error:
        print("-----------------------------------")
        print(f"Errore: {error}")

    except RuntimeError as error:
        print("-----------------------------------")
        print(f"Errore tecnico: {error}")


def list_clients_flow() -> list[dict]:
    print_title("LISTA CLIENTI")

    try:
        clients = get_clients_summary()

        if not clients:
            print("Nessun cliente trovato.")
            return []

        for index, client in enumerate(clients, start=1):
            print_client_card(client, index=index)

        return clients

    except RuntimeError as error:
        print(f"Errore tecnico: {error}")
        return []


def choose_client_from_list() -> dict | None:
    clients = list_clients_flow()

    if not clients:
        return None

    print("0. Annulla")
    print("-----------------------------------")

    choice = input("Seleziona cliente: ").strip()

    if choice == "0":
        return None

    if not choice.isdigit():
        print("Scelta non valida.")
        return None

    selected_index = int(choice) - 1

    if selected_index < 0 or selected_index >= len(clients):
        print("Scelta non valida.")
        return None

    return clients[selected_index]


def update_client_flow():
    print_title("MODIFICA CLIENTE")

    selected_client = choose_client_from_list()

    if not selected_client:
        print("Modifica annullata.")
        return

    print("Inserisci i nuovi dati del cliente.")
    print("Nota: per ora tutti i campi vanno reinseriti.")
    print("-----------------------------------")

    name = input("Nuovo nome cliente / azienda: ").strip()
    phone = input("Nuovo telefono: ").strip()
    email = input("Nuova email: ").strip()
    address = input("Nuovo indirizzo: ").strip()
    notes = input("Nuove note: ").strip()

    try:
        update_client(
            client_code=selected_client["client_code"],
            name=name,
            phone=phone,
            email=email,
            address=address,
            notes=notes,
        )

        print("-----------------------------------")
        print("Cliente modificato correttamente.")
        print(f"Codice cliente: {selected_client['client_code']}")

    except ValueError as error:
        print("-----------------------------------")
        print(f"Errore: {error}")

    except RuntimeError as error:
        print("-----------------------------------")
        print(f"Errore tecnico: {error}")


def deactivate_client_flow():
    print_title("DISATTIVA CLIENTE")

    selected_client = choose_client_from_list()

    if not selected_client:
        print("Disattivazione annullata.")
        return

    if not selected_client.get("is_active"):
        print("Cliente già disattivato.")
        return

    print(f"Stai per disattivare il cliente: {selected_client['name']}")
    confirm = input("Confermi? Scrivi SI per confermare: ").strip().upper()

    if confirm != "SI":
        print("Disattivazione annullata.")
        return

    try:
        deactivate_client(selected_client["client_code"])

        print("-----------------------------------")
        print("Cliente disattivato correttamente.")
        print(f"Codice cliente: {selected_client['client_code']}")

    except ValueError as error:
        print("-----------------------------------")
        print(f"Errore: {error}")

    except RuntimeError as error:
        print("-----------------------------------")
        print(f"Errore tecnico: {error}")


def manage_clients_menu(current_user: dict):
    menu_running = True

    while menu_running:
        print("-----------------------------------")
        print("GESTIONE CLIENTI")
        print("-----------------------------------")
        print("1. Crea nuovo cliente")
        print("2. Visualizza clienti")
        print("3. Modifica cliente")
        print("4. Disattiva cliente")
        print("0. Torna al menu principale")
        print("-----------------------------------")

        choice = input("Seleziona opzione: ").strip()

        if choice == "1":
            create_client_flow(current_user)

        elif choice == "2":
            list_clients_flow()

        elif choice == "3":
            update_client_flow()

        elif choice == "4":
            deactivate_client_flow()

        elif choice == "0":
            menu_running = False

        else:
            print("Opzione non valida.")