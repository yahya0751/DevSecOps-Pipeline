"""CWE-22 vulnerable 2: os.path.join does not stop ../ in user input."""
import os

from flask import Blueprint, request, send_file

bp = Blueprint("path_vuln_2", __name__)

UPLOAD_DIR = "/srv/uploads"


@bp.route("/download")
def download():
    name = request.args.get("file", "")
    return send_file(os.path.join(UPLOAD_DIR, name), as_attachment=True)
