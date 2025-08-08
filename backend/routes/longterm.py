from flask import Blueprint, jsonify
from services.stock_service import get_longterm_picks

longterm_bp = Blueprint("longterm", __name__)

@longterm_bp.get("/longterm")
def longterm():
    picks = get_longterm_picks()
    return jsonify({"picks": picks})
