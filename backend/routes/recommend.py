from flask import Blueprint, jsonify
from services.stock_service import get_today_pick

recommend_bp = Blueprint("recommend", __name__)

@recommend_bp.get("/recommend")
def recommend():
    pick = get_today_pick()
    return jsonify(pick)
