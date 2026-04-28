import sys
from getpass import getpass
from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT_DIR))


from app.constants import ROLE_ADMIN
from app.db.indexes import create_indexes
from app.services.user_service import create_user


def main():
    print("===================================")
    print("   Creazione primo utente ADMIN")
    print("===================================")

    create_indexes()

    username = input("Inserisci username admin: ")
    password = getpass("Inserisci password admin: ")

    try:
        user_id = create_user(
            username=username,
            plain_password=password,
            role=ROLE_ADMIN,
        )

        print("-----------------------------------")
        print("Utente admin creato correttamente.")
        print(f"ID MongoDB: {user_id}")

    except ValueError as error:
        print("-----------------------------------")
        print(f"Errore: {error}")

    except RuntimeError as error:
        print("-----------------------------------")
        print(f"Errore tecnico: {error}")


if __name__ == "__main__":
    main()