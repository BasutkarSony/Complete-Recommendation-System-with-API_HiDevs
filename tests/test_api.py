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


def test_health(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json["status"] == "healthy"


def test_metrics(client):
    response = client.get("/metrics")

    assert response.status_code == 200
    assert "users" in response.json
    assert "content_items" in response.json


def test_invalid_api_key(client):
    response = client.get(
        "/recommend/1",
        headers={"X-API-Key": "wrongkey"},
    )

    assert response.status_code == 401


def test_recommend(client):
    response = client.get(
        "/recommend/1",
        headers={"X-API-Key": "hidevs123"},
    )

    assert response.status_code == 200
    assert "recommendations" in response.json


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
    assert response.json["message"] == "Feedback recorded successfully"