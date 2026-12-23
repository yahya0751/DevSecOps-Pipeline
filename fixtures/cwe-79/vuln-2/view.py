"""CWE-79 vulnerable 2: the template turns escaping off with the safe filter."""
from flask import Blueprint, render_template, request

bp = Blueprint("xss_vuln_2", __name__, template_folder="templates")


@bp.route("/comment")
def show_comment():
    comment = request.args.get("comment", "")
    return render_template("comment_vuln_2.html", comment=comment)
