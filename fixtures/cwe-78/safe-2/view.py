"""CWE-78 safe 2: the same command as an argument list, no shell, input on an allow list."""
import subprocess

from flask import Blueprint, abort, request

bp = Blueprint("cmd_safe_2", __name__)

ALLOWED_HOSTS = {"localhost", "example.com"}


@bp.route("/ping")
def ping():
    host = request.args.get("host", "")
    if host not in ALLOWED_HOSTS:
        abort(400)
    status = subprocess.run(["ping", "-c", "1", host]).returncode
    return {"reachable": status == 0}
