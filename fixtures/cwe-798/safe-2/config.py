"""CWE-798 safe 2: the same secret key is read from an environment variable."""
import os


class Config:
    """Flask settings, loaded with app.config.from_object(Config)."""

    SESSION_COOKIE_SECURE = True
    SECRET_KEY = os.environ["SECRET_KEY"]
