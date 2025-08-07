# Nigerian-Stock-Market-Predictor
# 📈 Nigerian Stock Market Predictor & Recommender

A smart Python-based web application that predicts and recommends profitable Nigerian stocks to buy — powered by historical data, machine learning models, and user-friendly APIs.

---

## 🚀 Features

- ✅ Real-time price data fetching (Yahoo Finance & NSE scraping)
- ✅ Stock trend prediction using ML (Linear Regression)
- ✅ Stock scoring and recommendation engine
- ✅ Flask API endpoints to fetch predictions
- ✅ MySQL backend for storing stocks, predictions, and user preferences
- ✅ Extensible for frontend (React/Vue) integration

---

## 🛠️ Tech Stack

| Layer | Tools |
|-------|-------|
| Language | Python 3.11 |
| Backend Framework | Flask |
| Machine Learning | scikit-learn, NumPy, pandas |
| Data Source | Yahoo Finance (via `yfinance`) + NSE (via scraping or `investpy`) |
| Database | MySQL or SQLite (dev) |
| Frontend (optional) | React or Vue.js |
| Deployment | Render, Railway, or Heroku |

---

## 📂 Project Structure

```bash
nse-stock-predictor/
│
├── backend/
│   ├── app.py              # Flask app with API endpoints
│   ├── predictor.py        # ML logic for forecasting prices
│   ├── data_loader.py      # Stock data fetching (from yfinance or web)
│   ├── recommender.py      # Logic for suggesting high-potential stocks
│   ├── db.py               # MySQL connector & queries
│
├── .env                    # Secrets and DB configs
├── requirements.txt        # Python dependencies
└── README.md
