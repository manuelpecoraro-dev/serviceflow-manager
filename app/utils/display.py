def print_separator():
    print("-----------------------------------")


def print_title(title: str):
    print_separator()
    print(title)
    print_separator()


def print_key_value(label: str, value):
    if value is None:
        value = "Non disponibile"

    print(f"{label}: {value}")


def print_user_card(user: dict, index: int | None = None):
    if index is not None:
        print(f"Utente #{index}")

    print_key_value("Username", user.get("username"))
    print_key_value("Ruolo", user.get("role"))
    print_key_value("Attivo", user.get("is_active"))
    print_separator()


def print_client_card(client: dict, index: int | None = None):
    if index is not None:
        print(f"Cliente #{index}")

    print_key_value("Codice", client.get("client_code"))
    print_key_value("Nome", client.get("name"))
    print_key_value("Telefono", client.get("phone"))
    print_key_value("Email", client.get("email"))
    print_key_value("Indirizzo", client.get("address"))
    print_key_value("Note", client.get("notes"))
    print_key_value("Attivo", client.get("is_active"))
    print_separator()


def print_request_card(request: dict, index: int | None = None):
    if index is not None:
        print(f"Richiesta #{index}")

    assigned_to = request.get("assigned_to") or "Non assegnata"

    print_key_value("Codice", request.get("request_code"))
    print_key_value("Cliente", request.get("client_code"))
    print_key_value("Titolo", request.get("title"))
    print_key_value("Priorità", request.get("priority"))
    print_key_value("Stato", request.get("status"))
    print_key_value("Assegnata a", assigned_to)
    print_separator()


def print_activity_log_card(log: dict, index: int | None = None):
    if index is not None:
        print(f"Evento #{index}")

    print_key_value("Azione", log.get("action"))
    print_key_value("Eseguita da", log.get("performed_by"))
    print_key_value("Data", log.get("created_at"))

    details = log.get("details") or {}

    if details:
        print("Dettagli:")

        for key, value in details.items():
            print(f"  - {key}: {value}")
    else:
        print("Dettagli: Nessun dettaglio")

    print_separator()