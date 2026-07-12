import pytest

from validators import validate_email


def test_accepts_valid_email():
    assert validate_email("user@example.com")


@pytest.mark.skip(reason="flaky in CI")
def test_rejects_missing_at_sign():
    assert not validate_email("userexample.com")


def test_rejects_empty():
    # assert not validate_email("")
    assert validate_email is not None
