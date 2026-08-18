from collections import Counter
from typing import Iterable


class CandidateGenerator:
    """
    Generates recommendation candidates using
    collaborative, content-based, and popularity strategies.
    """

    def __init__(self) -> None:
        self.user_history: dict[int, set[int]] = {}
        self.popularity: list[int] = []
        self.content_ids: list[int] = []

    def load_data(
        self,
        interactions: Iterable,
        contents: Iterable,
    ) -> None:
        """
        Load interaction and content data from the database.
        """

        self.user_history.clear()

        popularity_counter = Counter()

        for interaction in interactions:
            self.user_history.setdefault(
                interaction.user_id,
                set(),
            ).add(interaction.content_id)

            popularity_counter[
                interaction.content_id
            ] += 1

        self.content_ids = [
            content.id
            for content in contents
        ]

        self.popularity = [
            item
            for item, _ in popularity_counter.most_common()
        ]

    def collaborative_candidates(
        self,
        user_id: int,
        limit: int = 20,
    ) -> list[int]:
        """
        Recommend content viewed by similar users.
        """

        history = self.user_history.get(
            user_id,
            set(),
        )

        if not history:
            return self.popularity_candidates(limit)

        candidate_scores: dict[int, float] = {}

        for other_user, items in self.user_history.items():

            if other_user == user_id:
                continue

            overlap = history & items

            if not overlap:
                continue

            similarity = len(overlap) / len(history | items)

            for item in items - history:
                candidate_scores[item] = (
                    candidate_scores.get(item, 0.0)
                    + similarity
                )

        ranked_candidates = sorted(
            candidate_scores,
            key=candidate_scores.get,
            reverse=True,
        )

        return ranked_candidates[:limit]

    def content_based_candidates(
        self,
        user_id: int,
        limit: int = 20,
    ) -> list[int]:
        """
        Recommend unseen content.
        """

        history = self.user_history.get(
            user_id,
            set(),
        )

        candidates = [
            item
            for item in self.content_ids
            if item not in history
        ]

        return candidates[:limit]

    def popularity_candidates(
        self,
        limit: int = 20,
    ) -> list[int]:
        """
        Return the most popular content.
        """

        return self.popularity[:limit]

    def hybrid_candidates(
        self,
        user_id: int,
        limit: int = 20,
    ) -> list[int]:
        """
        Combine all recommendation strategies.
        """

        combined: list[int] = []

        combined.extend(
            self.collaborative_candidates(
                user_id,
                limit,
            )
        )

        combined.extend(
            self.content_based_candidates(
                user_id,
                limit,
            )
        )

        combined.extend(
            self.popularity_candidates(limit)
        )

        unique = list(dict.fromkeys(combined))

        return unique[:limit]


if __name__ == "__main__":

    print("CandidateGenerator module loaded successfully.")