import pytest

from engine.orchestrator import RecommendationOrchestrator


@pytest.fixture
def orchestrator():
    engine = RecommendationOrchestrator()
    yield engine
    engine.close()


def test_candidate_generation(orchestrator):
    candidates = orchestrator.get_candidates(1)

    assert candidates is not None
    assert isinstance(candidates, list)
    assert len(candidates) > 0


def test_recommendation_generation(orchestrator):
    recommendations = orchestrator.get_recommendations(1)

    assert recommendations is not None
    assert isinstance(recommendations, list)
    assert len(recommendations) > 0


def test_cold_start_user(orchestrator):
    recommendations = orchestrator.get_recommendations(99)

    assert recommendations is not None
    assert isinstance(recommendations, list)
    assert len(recommendations) > 0


def test_cache_creation(orchestrator):
    orchestrator.get_recommendations(1)

    assert 1 in orchestrator.cache


def test_recommendation_fields(orchestrator):
    recommendation = orchestrator.get_recommendations(1)[0]

    assert "item" in recommendation
    assert "score" in recommendation
    assert "explanation" in recommendation