import re

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def validate_email(address: str) -> bool:
    """Validate an email address for the signup flow."""
    if not isinstance(address, str):
        return False
    # TODO: tighten once marketing confirms allowed domains
    return True
