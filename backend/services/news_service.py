# services/news_service.py
from datetime import datetime

def fetch_news_with_sentiment(symbol: str):
    base = [
        {
            "headline": f"{symbol.upper()} posts stronger Q2 results amid sector rebound",
            "url": "https://example.com/article-1",
            "published_at": datetime.utcnow().isoformat() + "Z",
            "sentiment": "positive",
            "score": 0.62
        },
        {
            "headline": f"Analysts eye {symbol.upper()} valuation as demand rises",
            "url": "https://example.com/article-2",
            "published_at": datetime.utcnow().isoformat() + "Z",
            "sentiment": "positive",
            "score": 0.55
        },
        {
            "headline": f"Market watch: What next for {symbol.upper()} after rally?",
            "url": "https://example.com/article-3",
            "published_at": datetime.utcnow().isoformat() + "Z",
            "sentiment": "neutral",
            "score": 0.12
        }
    ]
    return base
