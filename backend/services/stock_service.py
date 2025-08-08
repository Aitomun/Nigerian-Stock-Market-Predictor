# services/stock_service.py
from datetime import datetime

def get_today_pick():
    return {
        "date": datetime.utcnow().isoformat() + "Z",
        "stock": "GTCO",
        "signal": "BUY",
        "confidence": 0.78,
        "reasons": [
            "Positive earnings surprise",
            "Strong weekly volume",
            "Bullish news sentiment"
        ],
        "metrics": {
            "price": 44.50,
            "change_1d": 0.032,
            "volume_ratio": 1.4
        }
    }

def get_longterm_picks():
    return [
        {"stock": "MTNN", "horizon_months": 12, "thesis": "Telecoms growth; stable cashflows", "score": 0.74},
        {"stock": "SEPLAT", "horizon_months": 9, "thesis": "Energy demand; FX tailwinds", "score": 0.69},
        {"stock": "GTCO", "horizon_months": 6, "thesis": "Banking profitability; ROE uptrend", "score": 0.66},
    ]
