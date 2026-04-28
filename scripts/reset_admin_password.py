import sys
from getpass import getpass
from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT_DIR))


from app.services.user_service import reset_user_password


def main():
    print("===================================")
    print("   Reset password utente")
    print("===================================")

    username = input("Username da resettare [admin]: ").strip()

    if not username:
        username = "admin"

    new_password = getpass("Nuova password: ")
    confirm_password = getpass("Conferma nuova password: ")

    if new_password != confirm_password:
        print("-----------------------------------")
        print("Errore: le password non coincidono.")
        return

    try:
        reset_user_password(
            username=username,
            new_plain_password=new_password,
        )

        print("-----------------------------------")
        print("Password aggiornata correttamente.")

    except ValueError as error:
        print("-----------------------------------")
        print(f"Errore: {error}")

    except RuntimeError as error:
        print("-----------------------------------")
        print(f"Errore tecnico: {error}")


if __name__ == "__main__":
    main()