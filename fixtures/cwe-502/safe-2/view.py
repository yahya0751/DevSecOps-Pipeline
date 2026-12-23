"""CWE-502 safe 2: the same cookie is loaded with json.loads."""
import base64
import json

from flask import Blueprint, request

bp = Blueprint("pickle_safe_2", __name__)


@bp.route("/preferences")
def load_preferences():
    raw = base64.b64decode(request.cookies.get("prefs", ""))
    prefs = json.loads(raw)
    return {"theme": prefs["theme"]}
