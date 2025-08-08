# Backend (Flask API)

### Endpoints
- `GET /api/v1/health` — quick health check
- `GET /api/v1/recommend` — today's pick (mock)
- `GET /api/v1/news/<symbol>` — news+sentiment (mock)
- `GET /api/v1/longterm` — long-term picks (mock)

### Run locally
```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

### Test
```bash
curl http://127.0.0.1:5000/api/v1/health
curl http://127.0.0.1:5000/api/v1/recommend
curl http://127.0.0.1:5000/api/v1/news/GTCO
curl http://127.0.0.1:5000/api/v1/longterm
```
