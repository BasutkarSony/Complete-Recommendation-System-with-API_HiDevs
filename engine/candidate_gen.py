from collections import Counter


class CandidateGenerator:
    """
    Generates recommendation candidates using data
    loaded from the database.
    """

    def __init__(self):
        self.user_history = {}
        self.popularity = []
        self.content_ids = []

    def load_data(self, interactions, contents):
        """
        Load interaction and content data from the database.
        """

        self.user_history.clear()

        popularity_counter = Counter()

        for interaction in interactions:
            self.user_history.setdefault(
                interaction.user_id,
                set()
            ).add(interaction.content_id)

            popularity_counter[interaction.content_id] += 1

        self.content_ids = [content.id for content in contents]

        self.popularity = [
            item
            for item, _ in popularity_counter.most_common()
        ]

    def collaborative_candidates(self, user_id, limit=20):
        """
        Recommend content viewed by similar users.
        """

        history = self.user_history.get(user_id, set())

        if not history:
            return self.popularity_candidates(limit)

        candidates = set()

        for other_user, items in self.user_history.items():

            if other_user == user_id:
                continue

            if history & items:
                candidates.update(items - history)

        return list(candidates)[:limit]

    def content_based_candidates(self, user_id, limit=20):
        """
        Simple content recommendation.
        Currently returns unseen content.
        """

        history = self.user_history.get(user_id, set())

        candidates = [
            item
            for item in self.content_ids
            if item not in history
        ]

        return candidates[:limit]

    def popularity_candidates(self, limit=20):
        """
        Most popular content.
        """

        return self.popularity[:limit]

    def hybrid_candidates(self, user_id, limit=20):

        combined = []

        combined.extend(
            self.collaborative_candidates(user_id, limit)
        )

        combined.extend(
            self.content_based_candidates(user_id, limit)
        )

        combined.extend(
            self.popularity_candidates(limit)
        )

        unique = list(dict.fromkeys(combined))

        return unique[:limit]