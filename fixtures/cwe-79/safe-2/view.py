"""CWE-79 safe 2: the same template with automatic escaping left on."""
from flask import Blueprint, render_template, request

bp = Blueprint("xss_safe_2", __name__, template_folder="templates")


@bp.route("/comment")
def show_comment():
    comment = request.args.get("comment", "")
    return render_template("comment_safe_2.html", comment=comment)
