"""CWE-89 vulnerable 2: user input is placed in a LIKE query with an f-string."""
import sqlite3

from flask import Blueprint, request

bp = Blueprint("sql_vuln_2", __name__)


@bp.route("/products")
def search_products():
    term = request.args.get("q", "")
    db = sqlite3.connect("shop.db")
    cursor = db.cursor()
    cursor.execute(f"SELECT id, name FROM products WHERE name LIKE '%{term}%'")
    return {"products": cursor.fetchall()}
