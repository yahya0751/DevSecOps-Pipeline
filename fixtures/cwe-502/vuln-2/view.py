"""CWE-502 vulnerable 2: a cookie is decoded and loaded with pickle."""
import base64
import pickle

from flask import Blueprint, request

bp = Blueprint("pickle_vuln_2", __name__)


@bp.route("/preferences")
def load_preferences():
    raw = base64.b64decode(request.cookies.get("prefs", ""))
    prefs = pickle.loads(raw)
    return {"theme": prefs["theme"]}
