"""CWE-502 safe 1: the same data is loaded with json.loads."""
import json

from flask import Blueprint, request

bp = Blueprint("pickle_safe_1", __name__)


@bp.route("/cart", methods=["POST"])
def load_cart():
    cart = json.loads(request.data)
    return {"items": len(cart)}
