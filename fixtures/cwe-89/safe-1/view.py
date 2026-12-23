"""CWE-89 safe 1: the same query, written as a parameterised query."""
import sqlite3

from flask import Blueprint, request

bp = Blueprint("sql_safe_1", __name__)


@bp.route("/user")
def find_user():
    name = request.args.get("name", "")
    db = sqlite3.connect("shop.db")
    rows = db.execute("SELECT id, name FROM users WHERE name = ?", (name,)).fetchall()
    return {"users": rows}
