import pytest

from api.app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


def test_home(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.is_json
    assert response.json["status"] == "running"
    assert "endpoints" in response.json


def test_health(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.is_json
    assert response.json["status"] == "healthy"
    assert response.json["service"] == "Recommendation API"


def test_metrics(client):
    response = client.get("/metrics")

    assert response.status_code == 200
    assert response.is_json
    assert "users" in response.json
    assert "content_items" in response.json
    assert "cache_size" in response.json

    assert response.json["users"] >= 0
    assert response.json["content_items"] >= 0
    assert response.json["cache_size"] >= 0


def test_invalid_api_key(client):
    response = client.get(
        "/recommend/1",
        headers={"X-API-Key": "wrongkey"},
    )

    assert response.status_code == 401
    assert response.is_json
    assert response.json["error"] == "Invalid API Key"


def test_missing_api_key(client):
    response = client.get("/recommend/1")

    assert response.status_code == 401
    assert response.is_json
    assert response.json["error"] == "Invalid API Key"


def test_recommend(client):
    response = client.get(
        "/recommend/1",
        headers={"X-API-Key": "hidevs123"},
    )

    assert response.status_code == 200
    assert response.is_json

    data = response.json

    assert "request_id" in data
    assert "user_id" in data
    assert "response_time_ms" in data
    assert "recommendations" in data

    assert data["user_id"] == 1
    assert isinstance(data["request_id"], str)
    assert isinstance(data["response_time_ms"], (int, float))
    assert isinstance(data["recommendations"], list)


def test_recommendation_structure(client):
    response = client.get(
        "/recommend/1",
        headers={"X-API-Key": "hidevs123"},
    )

    assert response.status_code == 200

    recommendations = response.json["recommendations"]

    assert len(recommendations) > 0

    for recommendation in recommendations:
        assert "item" in recommendation
        assert "score" in recommendation
        assert "explanation" in recommendation

        assert isinstance(recommendation["item"], int)
        assert isinstance(recommendation["score"], (int, float))
        assert isinstance(recommendation["explanation"], str)

        assert 0.0 <= recommendation["score"] <= 1.0


def test_feedback(client):
    response = client.post(
        "/feedback",
        headers={"X-API-Key": "hidevs123"},
        json={
            "user_id": 1,
            "content_id": 20,
            "rating": 5,
        },
    )

    assert response.status_code == 200
    assert response.is_json
    assert response.json["message"] == "Feedback recorded successfully"


def test_feedback_invalid_api_key(client):
    response = client.post(
        "/feedback",
        headers={"X-API-Key": "wrongkey"},
        json={
            "user_id": 1,
            "content_id": 20,
            "rating": 5,
        },
    )

    assert response.status_code == 401
    assert response.json["error"] == "Invalid API Key"


def test_feedback_invalid_json(client):
    response = client.post(
        "/feedback",
        headers={"X-API-Key": "hidevs123"},
        data="invalid-json",
        content_type="application/json",
    )

    assert response.status_code == 400
    assert response.is_json


def test_feedback_missing_field(client):
    response = client.post(
        "/feedback",
        headers={"X-API-Key": "hidevs123"},
        json={
            "user_id": 1,
            "content_id": 20,
        },
    )

    assert response.status_code == 400
    assert response.is_json
    assert "rating is required" == response.json["error"]


def test_feedback_missing_user_id(client):
    response = client.post(
        "/feedback",
        headers={"X-API-Key": "hidevs123"},
        json={
            "content_id": 20,
            "rating": 5,
        },
    )

    assert response.status_code == 400
    assert response.json["error"] == "user_id is required"


def test_feedback_missing_content_id(client):
    response = client.post(
        "/feedback",
        headers={"X-API-Key": "hidevs123"},
        json={
            "user_id": 1,
            "rating": 5,
        },
    )

    assert response.status_code == 400
    assert response.json["error"] == "content_id is required"