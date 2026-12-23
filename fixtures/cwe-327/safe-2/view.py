"""CWE-327 safe 2: the same form, hashed with generate_password_hash."""
from flask import Blueprint, request
from werkzeug.security import generate_password_hash

bp = Blueprint("hash_safe_2", __name__)


@bp.route("/register", methods=["POST"])
def register():
    password_hash = generate_password_hash(request.form["password"])
    return {"user": request.form["user"], "password_hash": password_hash}
