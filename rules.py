def has_uppercase(password):
    for ch in password:
        if ch.isupper():
            return True
    return False


def has_lowercase(password):
    for ch in password:
        if ch.islower():
            return True
    return False


def has_digit(password):
    for ch in password:
        if ch.isdigit():
            return True
    return False


def check_length(password, min_length=8):
    return len(password) >= min_length
