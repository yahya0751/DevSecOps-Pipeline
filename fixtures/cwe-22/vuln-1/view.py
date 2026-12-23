"""CWE-22 vulnerable 1: user input is joined into the path given to open()."""
from flask import Blueprint, request

bp = Blueprint("path_vuln_1", __name__)

REPORTS_DIR = "/srv/reports"


@bp.route("/report")
def read_report():
    name = request.args.get("name", "")
    with open(REPORTS_DIR + "/" + name) as f:
        return f.read()
