"""CWE-327 safe 1: the same password is hashed with generate_password_hash."""
from werkzeug.security import generate_password_hash


def store_password(users, username, password):
    users[username] = generate_password_hash(password)
