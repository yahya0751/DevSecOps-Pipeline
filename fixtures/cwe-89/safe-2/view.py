"""CWE-89 safe 2: the same LIKE query, with the pattern passed as a parameter."""
import sqlite3

from flask import Blueprint, request

bp = Blueprint("sql_safe_2", __name__)


@bp.route("/products")
def search_products():
    term = request.args.get("q", "")
    db = sqlite3.connect("shop.db")
    cursor = db.cursor()
    cursor.execute("SELECT id, name FROM products WHERE name LIKE ?", (f"%{term}%",))
    return {"products": cursor.fetchall()}
