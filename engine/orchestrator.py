from typing import Any

from data.database import SessionLocal
from data.models import Interaction
from data.repositories import (
    UserRepository,
    ContentRepository,
    SkillRepository,
    InteractionRepository,
)

from engine.candidate_gen import CandidateGenerator
from engine.scorer import (
    RecommendationScorer,
    relevance,
    popularity,
    recency,
)


class RecommendationOrchestrator:
    """
    Main orchestration layer for the recommendation system.
    """

    def __init__(self) -> None:
        self.db = SessionLocal()

        # Repository Layer
        self.user_repo = UserRepository(self.db)
        self.content_repo = ContentRepository(self.db)
        self.skill_repo = SkillRepository(self.db)
        self.interaction_repo = InteractionRepository(self.db)

        # Recommendation Components
        self.candidate_generator = CandidateGenerator()

        self.scorer = RecommendationScorer()

        self.scorer.add_scorer(
            "Relevance",
            relevance,
            0.5,
        )

        self.scorer.add_scorer(
            "Popularity",
            popularity,
            0.3,
        )

        self.scorer.add_scorer(
            "Recency",
            recency,
            0.2,
        )

        # In-memory cache
        self.cache: dict[int, list[dict[str, Any]]] = {}

        self.initialize()

    def initialize(self) -> None:
        """Load database data into the recommendation engine."""

        interactions = self.db.query(Interaction).all()
        contents = self.content_repo.get_all_content()

        self.candidate_generator.load_data(
            interactions,
            contents,
        )

    def get_candidates(
        self,
        user_id: int,
    ) -> list[int]:
        """Return candidate items."""

        return self.candidate_generator.hybrid_candidates(
            user_id
        )

    def get_recommendations(
        self,
        user_id: int,
        limit: int = 10,
    ) -> list[dict[str, Any]]:
        """Generate ranked recommendations."""

        if user_id in self.cache:
            return self.cache[user_id][:limit]

        candidates = self.get_candidates(user_id)

        contents = self.content_repo.get_all_content()

        popularity_scores = {
            content.id: min(
                content.popularity / 100.0,
                1.0,
            )
            for content in contents
        }

        context = {
            "relevance": {
                item: 0.8
                for item in candidates
            },
            "popularity": popularity_scores,
            "recency": {
                item: 0.7
                for item in candidates
            },
        }

        recommendations = self.scorer.rank_candidates(
            user_id=user_id,
            candidates=candidates,
            limit=limit,
            context=context,
        )

        self.cache[user_id] = recommendations

        return recommendations

    def record_feedback(
        self,
        user_id: int,
        content_id: int,
        rating: int,
    ) -> None:
        """Record user feedback."""

        self.interaction_repo.record_interaction(
            user_id=user_id,
            content_id=content_id,
            interaction_type="feedback",
            rating=rating,
        )

        # Clear cached recommendations
        self.cache.pop(user_id, None)

    def close(self) -> None:
        """Close database session."""

        self.db.close()


if __name__ == "__main__":

    orchestrator = RecommendationOrchestrator()

    print("Recommendations for User 1")

    recommendations = orchestrator.get_recommendations(1)

    for recommendation in recommendations:
        print(recommendation)

    print()

    print("Recommendations for Cold Start User")

    recommendations = orchestrator.get_recommendations(99)

    for recommendation in recommendations:
        print(recommendation)

    orchestrator.close()