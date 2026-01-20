import pytest
from validators import validate_email, validate_phone, validate_password

@pytest.mark.parametrize("email,expected", [
    ("test@example.com", True),
    ("user.name@mail.com", True),
    ("bademail", False),
    ("no@dot", False),
    ("@missing.com", False),
])
def test_validate_email(email, expected):
    assert validate_email(email) == expected

@pytest.mark.parametrize("phone,expected", [
    ("1234567890", True),
    ("0987654321", True),
    ("12345", False),
    ("abcdefghij", False),
    ("123-456-7890", False),
])
def test_validate_phone(phone, expected):
    assert validate_phone(phone) == expected

@pytest.mark.parametrize("password,expected", [
    ("Password1", True),
    ("passWORD1", True),
    ("password1", False),   # no uppercase
    ("PASSWORD1", False),   # no lowercase
    ("Password", False),    # no number
    ("Pass1", False),       # too short
])
def test_validate_password(password, expected):
    assert validate_password(password) == expected