from flask import Flask, jsonify, request
import logging
import os
from dotenv import load_dotenv
import time
import uuid

from engine.orchestrator import RecommendationOrchestrator
load_dotenv()
app = Flask(__name__)

# Configure logging
logging.basicConfig(level=logging.INFO)

# Initialize recommendation engine
engine = RecommendationOrchestrator()

# API Key (can be overridden using environment variable)
API_KEY = os.getenv("API_KEY", "hidevs123")


def validate_api_key() -> bool:
    key = request.headers.get("X-API-Key")
    return key == API_KEY


@app.before_request
def before_request() -> None:
    request.request_id = str(uuid.uuid4())
    logging.info(
        f"[{request.request_id}] {request.method} {request.path}"
    )


@app.get("/")
def home():
    return jsonify({
        "service": "Complete Recommendation System API",
        "status": "running",
        "version": "1.0",
        "endpoints": [
            "/health",
            "/metrics",
            "/recommend/<user_id>",
            "/feedback"
        ]
    })


@app.get("/health")
def health():
    return jsonify({
        "status": "healthy",
        "service": "Recommendation API"
    })


@app.get("/metrics")
def metrics():
    return jsonify({
        "users": len(engine.candidate_generator.user_history),
        "content_items": len(engine.candidate_generator.content_ids),
        "cache_size": len(engine.cache)
    })


@app.get("/recommend/<int:user_id>")
def recommend(user_id):

    if not validate_api_key():
        return jsonify({
            "error": "Invalid API Key"
        }), 401

    start = time.time()

    recommendations = engine.get_recommendations(
        user_id=user_id,
        limit=10
    )

    elapsed = round((time.time() - start) * 1000, 2)

    return jsonify({
        "request_id": request.request_id,
        "user_id": user_id,
        "response_time_ms": elapsed,
        "recommendations": recommendations
    })


@app.post("/feedback")
def feedback():

    if not validate_api_key():
        return jsonify({
            "error": "Invalid API Key"
        }), 401

    data = request.get_json(silent=True)

    if not data:
        return jsonify({
            "error": "Invalid JSON"
        }), 400

    required = [
        "user_id",
        "content_id",
        "rating"
    ]

    for field in required:
        if field not in data:
            return jsonify({
                "error": f"{field} is required"
            }), 400

    engine.record_feedback(
        data["user_id"],
        data["content_id"],
        data["rating"]
    )

    return jsonify({
        "message": "Feedback recorded successfully"
    })


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )