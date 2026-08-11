import pytest

from engine.orchestrator import RecommendationOrchestrator


@pytest.fixture
def orchestrator():
    engine = RecommendationOrchestrator()
    yield engine
    engine.close()


def test_candidate_generation(orchestrator):
    candidates = orchestrator.get_candidates(1)

    assert isinstance(candidates, list)
    assert len(candidates) > 0
    assert all(isinstance(item, int) for item in candidates)


def test_recommendation_generation(orchestrator):
    recommendations = orchestrator.get_recommendations(1)

    assert isinstance(recommendations, list)
    assert len(recommendations) > 0
    assert len(recommendations) <= 10


def test_recommendation_scores_are_valid(orchestrator):
    recommendations = orchestrator.get_recommendations(1)

    scores = [item["score"] for item in recommendations]

    assert all(0.0 <= score <= 1.0 for score in scores)
    assert scores == sorted(scores, reverse=True)


def test_recommendation_fields(orchestrator):
    recommendations = orchestrator.get_recommendations(1)

    for recommendation in recommendations:
        assert "item" in recommendation
        assert "score" in recommendation
        assert "explanation" in recommendation

        assert isinstance(recommendation["item"], int)
        assert isinstance(recommendation["score"], float)
        assert isinstance(recommendation["explanation"], str)


def test_cold_start_user(orchestrator):
    recommendations = orchestrator.get_recommendations(99)

    assert isinstance(recommendations, list)
    assert len(recommendations) > 0


def test_recommendation_limit(orchestrator):
    recommendations = orchestrator.get_recommendations(
        1,
        limit=3,
    )

    assert len(recommendations) <= 3


def test_cache_creation(orchestrator):
    first_result = orchestrator.get_recommendations(1)

    assert 1 in orchestrator.cache
    assert orchestrator.cache[1] == first_result


def test_cache_is_reused(orchestrator):
    first_result = orchestrator.get_recommendations(1)
    second_result = orchestrator.get_recommendations(1)

    assert first_result == second_result
    assert 1 in orchestrator.cache


def test_feedback_clears_cache(orchestrator):
    orchestrator.get_recommendations(1)

    assert 1 in orchestrator.cache

    orchestrator.record_feedback(
        user_id=1,
        content_id=20,
        rating=5,
    )

    assert 1 not in orchestrator.cache


def test_zero_limit_returns_empty_list(orchestrator):
    recommendations = orchestrator.get_recommendations(
        1,
        limit=0,
    )

    assert recommendations == []