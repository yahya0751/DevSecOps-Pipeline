"""CWE-79 safe 1: the same page, built by a Jinja2 template with automatic escaping."""
from flask import Blueprint, render_template_string, request

bp = Blueprint("xss_safe_1", __name__)


@bp.route("/hello")
def hello():
    name = request.args.get("name", "")
    return render_template_string("<h1>Hello {{ name }}</h1>", name=name)
