from flask import Blueprint, jsonify
from services.news_service import fetch_news_with_sentiment

news_bp = Blueprint("news", __name__)

@news_bp.get("/news/<symbol>")
def news(symbol):
    items = fetch_news_with_sentiment(symbol)
    return jsonify({"symbol": symbol.upper(), "news": items})
