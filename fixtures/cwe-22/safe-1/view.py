"""CWE-22 safe 1: the same file, served with send_from_directory."""
from flask import Blueprint, request, send_from_directory

bp = Blueprint("path_safe_1", __name__)

REPORTS_DIR = "/srv/reports"


@bp.route("/report")
def read_report():
    name = request.args.get("name", "")
    return send_from_directory(REPORTS_DIR, name)
