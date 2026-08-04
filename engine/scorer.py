from typing import Any, Callable


class RecommendationScorer:
    """Scores and ranks recommendation candidates."""

    def __init__(self) -> None:
        self.scorers: list[dict[str, Any]] = []

    def add_scorer(
        self,
        name: str,
        function: Callable,
        weight: float,
    ) -> None:
        """Register a scoring function with a weight."""

        self.scorers.append({
            "name": name,
            "function": function,
            "weight": weight,
        })

    def calculate_score(
        self,
        user_id: int,
        item_id: Any,
        context: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """Calculate weighted score for an item."""

        if context is None:
            context = {}

        total_weight = sum(
            scorer["weight"]
            for scorer in self.scorers
        )

        if total_weight == 0:
            return {
                "score": 0.0,
                "explanation": "No scoring functions registered.",
            }

        final_score = 0.0
        explanation: list[str] = []

        for scorer in self.scorers:
            score = scorer["function"](
                user_id,
                item_id,
                context,
            )

            score = max(0.0, min(score, 1.0))

            final_score += score * scorer["weight"]
            explanation.append(
                f"{scorer['name']}={score:.2f}"
            )

        final_score /= total_weight

        return {
            "score": round(final_score, 3),
            "explanation": ", ".join(explanation),
        }

    def rank_candidates(
        self,
        user_id: int,
        candidates: list[Any],
        limit: int = 10,
        context: dict[str, Any] | None = None,
    ) -> list[dict[str, Any]]:
        """Rank candidates based on score."""

        ranked: list[dict[str, Any]] = []

        for item in candidates:
            result = self.calculate_score(
                user_id,
                item,
                context,
            )

            ranked.append({
                "item": item,
                "score": result["score"],
                "explanation": result["explanation"],
            })

        ranked.sort(
            key=lambda recommendation: recommendation["score"],
            reverse=True,
        )

        return ranked[:limit]


# -----------------------------
# Example scoring functions
# -----------------------------

def relevance(
    user_id: int,
    item_id: Any,
    context: dict[str, Any],
) -> float:
    return context.get(
        "relevance",
        {},
    ).get(item_id, 0.5)


def popularity(
    user_id: int,
    item_id: Any,
    context: dict[str, Any],
) -> float:
    return context.get(
        "popularity",
        {},
    ).get(item_id, 0.5)


def recency(
    user_id: int,
    item_id: Any,
    context: dict[str, Any],
) -> float:
    return context.get(
        "recency",
        {},
    ).get(item_id, 0.5)


if __name__ == "__main__":

    scorer = RecommendationScorer()

    scorer.add_scorer(
        "Relevance",
        relevance,
        0.5,
    )

    scorer.add_scorer(
        "Popularity",
        popularity,
        0.3,
    )

    scorer.add_scorer(
        "Recency",
        recency,
        0.2,
    )

    context = {
        "relevance": {
            "A": 0.9,
            "B": 0.7,
            "C": 0.4,
        },
        "popularity": {
            "A": 0.6,
            "B": 0.9,
            "C": 0.8,
        },
        "recency": {
            "A": 0.8,
            "B": 0.4,
            "C": 0.9,
        },
    }

    recommendations = scorer.rank_candidates(
        user_id=1,
        candidates=["A", "B", "C"],
        context=context,
    )

    for item in recommendations:
        print(item)