"""CWE-22 safe 2: the same download, served with send_from_directory."""
from flask import Blueprint, request, send_from_directory

bp = Blueprint("path_safe_2", __name__)

UPLOAD_DIR = "/srv/uploads"


@bp.route("/download")
def download():
    name = request.args.get("file", "")
    return send_from_directory(UPLOAD_DIR, name, as_attachment=True)
