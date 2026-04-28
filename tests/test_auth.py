import pytest

from app.auth.password_utils import hash_password, verify_password


def test_hash_password_creates_different_text():
    plain_password = "Password123"

    hashed_password = hash_password(plain_password)

    assert hashed_password != plain_password
    assert isinstance(hashed_password, str)


def test_verify_password_accepts_correct_password():
    plain_password = "Password123"

    hashed_password = hash_password(plain_password)

    assert verify_password(plain_password, hashed_password) is True


def test_verify_password_rejects_wrong_password():
    plain_password = "Password123"
    wrong_password = "WrongPassword123"

    hashed_password = hash_password(plain_password)

    assert verify_password(wrong_password, hashed_password) is False


def test_short_password_raises_error():
    with pytest.raises(ValueError):
        hash_password("123")