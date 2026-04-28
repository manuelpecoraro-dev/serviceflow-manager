import re

from app.constants import PHONE_MIN_DIGITS


KNOWN_LABEL_PREFIXES = [
    "nome cliente / azienda",
    "nome cliente",
    "azienda",
    "telefono",
    "email",
    "indirizzo",
    "note",
    "codice cliente",
    "titolo richiesta",
    "descrizione problema",
]


def clean_labeled_input(value: str) -> str:
    if not value:
        return ""

    clean_value = value.strip()

    if ":" not in clean_value:
        return clean_value

    possible_label, real_value = clean_value.split(":", 1)
    normalized_label = possible_label.strip().lower()

    if normalized_label in KNOWN_LABEL_PREFIXES:
        return real_value.strip()

    return clean_value


def is_required(value: str) -> bool:
    return bool(value and value.strip())


def has_min_length(value: str, min_length: int) -> bool:
    return len(value.strip()) >= min_length


def is_valid_email(email: str) -> bool:
    if not email:
        return False

    email_pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    return re.match(email_pattern, email.strip()) is not None


def count_digits(value: str) -> int:
    return sum(1 for character in value if character.isdigit())


def is_valid_phone(phone: str) -> bool:
    if not phone:
        return False

    return count_digits(phone) >= PHONE_MIN_DIGITS