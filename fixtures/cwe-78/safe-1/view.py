"""CWE-78 safe 1: the same command as an argument list, no shell, input on an allow list."""
import subprocess

from flask import Blueprint, abort, request

bp = Blueprint("cmd_safe_1", __name__)

ALLOWED_HOSTS = {"localhost", "example.com"}


@bp.route("/lookup")
def lookup():
    host = request.args.get("host", "")
    if host not in ALLOWED_HOSTS:
        abort(400)
    return subprocess.check_output(["nslookup", host])
