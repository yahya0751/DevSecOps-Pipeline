"""CWE-798 vulnerable 2: the Flask secret key is written in the code. The key is fake."""
class Config:
    """Flask settings, loaded with app.config.from_object(Config)."""

    SESSION_COOKIE_SECURE = True
    SECRET_KEY = "724a1f2b47534deba5d814e514ebe3bc9ca8dd5eaea448c0"
