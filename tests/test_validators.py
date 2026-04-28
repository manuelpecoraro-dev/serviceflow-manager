from app.utils.validators import (
    clean_labeled_input,
    has_min_length,
    is_valid_email,
    is_valid_phone,
)


def test_clean_labeled_input_removes_label():
    value = clean_labeled_input("Email: rossi@email.it")

    assert value == "rossi@email.it"


def test_clean_labeled_input_removes_extra_spaces():
    value = clean_labeled_input("   Mario Rossi   ")

    assert value == "Mario Rossi"


def test_valid_email_is_accepted():
    assert is_valid_email("rossi@email.it") is True


def test_invalid_email_is_rejected():
    assert is_valid_email("marioemail.it") is False


def test_valid_phone_is_accepted():
    assert is_valid_phone("3331234567") is True


def test_invalid_phone_is_rejected():
    assert is_valid_phone("abc123") is False


def test_has_min_length_true():
    assert has_min_length("Problema impianto", 5) is True


def test_has_min_length_false():
    assert has_min_length("abc", 5) is False