from config import (
    TFIDF_WEIGHT,
    SEMANTIC_WEIGHT,
    SKILL_WEIGHT
)


class HybridMatcher:

    def calculate(
        self,
        tfidf_score: float,
        semantic_score: float,
        skill_score: float | None
    ) -> float:

        weighted_score = (
            tfidf_score * TFIDF_WEIGHT
            + semantic_score * SEMANTIC_WEIGHT
        )

        total_weight = (
            TFIDF_WEIGHT + SEMANTIC_WEIGHT
        )

        if skill_score is not None:

            weighted_score += (
                skill_score * SKILL_WEIGHT
            )

            total_weight += SKILL_WEIGHT

        final_score = weighted_score / total_weight

        return round(
            min(100.0, max(0.0, final_score)),
            2
        )