"""CWE-79 vulnerable 1: user input is returned as HTML without escaping."""
from flask import Blueprint, request

bp = Blueprint("xss_vuln_1", __name__)


@bp.route("/hello")
def hello():
    name = request.args.get("name", "")
    return "<h1>Hello " + name + "</h1>"
