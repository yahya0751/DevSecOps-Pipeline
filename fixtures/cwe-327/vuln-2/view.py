"""CWE-327 vulnerable 2: MD5 is chosen by name with hashlib.new."""
import hashlib

from flask import Blueprint, request

bp = Blueprint("hash_vuln_2", __name__)


@bp.route("/register", methods=["POST"])
def register():
    password_hash = hashlib.new("md5", request.form["password"].encode()).hexdigest()
    return {"user": request.form["user"], "password_hash": password_hash}
