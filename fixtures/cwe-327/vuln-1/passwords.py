"""CWE-327 vulnerable 1: a password is hashed with MD5."""
import hashlib


def store_password(users, username, password):
    users[username] = hashlib.md5(password.encode()).hexdigest()
