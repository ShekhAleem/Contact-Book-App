
import re

def validate_name(name):
    if not name.strip():
        return False
    return True


def validate_phone(phone):
    if not phone.isdigit() or len(phone) != 10:
        return False
    return True


def validate_email(email):
    pattern = r'^[\w.-]+@[\w.-]+\.[a-zA-Z]{2,}$'
    if re.match(pattern, email):
        return True
    return False
