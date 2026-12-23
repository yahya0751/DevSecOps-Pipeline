"""CWE-78 vulnerable 1: user input is joined into a shell command."""
import subprocess

from flask import Blueprint, request

bp = Blueprint("cmd_vuln_1", __name__)


@bp.route("/lookup")
def lookup():
    host = request.args.get("host", "")
    return subprocess.check_output("nslookup " + host, shell=True)
