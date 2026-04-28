import bcrypt

from app.constants import BCRYPT_ROUNDS, PASSWORD_MIN_LENGTH


def validate_password_strength(password: str) -> bool:
    if not password:
        return False

    return len(password) >= PASSWORD_MIN_LENGTH


def hash_password(plain_password: str) -> str:
    if not validate_password_strength(plain_password):
        raise ValueError(
            f"La password deve contenere almeno {PASSWORD_MIN_LENGTH} caratteri."
        )

    password_bytes = plain_password.encode("utf-8")
    salt = bcrypt.gensalt(rounds=BCRYPT_ROUNDS)
    hashed_password = bcrypt.hashpw(password_bytes, salt)

    return hashed_password.decode("utf-8")


def verify_password(plain_password: str, password_hash: str) -> bool:
    if not plain_password or not password_hash:
        return False

    password_bytes = plain_password.encode("utf-8")
    hash_bytes = password_hash.encode("utf-8")

    return bcrypt.checkpw(password_bytes, hash_bytes)