"""CWE-89 vulnerable 1: user input is joined into the query with +."""
import sqlite3

from flask import Blueprint, request

bp = Blueprint("sql_vuln_1", __name__)


@bp.route("/user")
def find_user():
    name = request.args.get("name", "")
    db = sqlite3.connect("shop.db")
    rows = db.execute("SELECT id, name FROM users WHERE name = '" + name + "'").fetchall()
    return {"users": rows}
