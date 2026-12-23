"""CWE-78 vulnerable 2: user input is placed in an os.system command."""
import os

from flask import Blueprint, request

bp = Blueprint("cmd_vuln_2", __name__)


@bp.route("/ping")
def ping():
    host = request.args.get("host", "")
    status = os.system(f"ping -c 1 {host}")
    return {"reachable": status == 0}
