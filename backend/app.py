from flask import Flask, jsonify
from flask_cors import CORS
from routes.recommend import recommend_bp
from routes.news import news_bp
from routes.longterm import longterm_bp

def create_app():
    app = Flask(__name__)
    CORS(app)
    app.register_blueprint(recommend_bp, url_prefix="/api/v1")
    app.register_blueprint(news_bp, url_prefix="/api/v1")
    app.register_blueprint(longterm_bp, url_prefix="/api/v1")

    @app.route("/api/v1/health")
    def health():
        return jsonify(status="ok")

    return app

app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
