"""CWE-502 vulnerable 1: the request body is loaded with pickle."""
import pickle

from flask import Blueprint, request

bp = Blueprint("pickle_vuln_1", __name__)


@bp.route("/cart", methods=["POST"])
def load_cart():
    cart = pickle.loads(request.data)
    return {"items": len(cart)}
