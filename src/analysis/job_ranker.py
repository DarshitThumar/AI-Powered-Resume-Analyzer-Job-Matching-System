import pandas as pd

from src.schemas import MatchResult


class JobRanker:

    def rank(
        self,
        results: list[MatchResult]
    ) -> list[MatchResult]:

        return sorted(
            results,
            key=lambda result: result.final_score,
            reverse=True
        )

    def to_dataframe(
        self,
        results: list[MatchResult]
    ) -> pd.DataFrame:

        ranked = self.rank(results)

        rows = []

        for index, result in enumerate(ranked, start=1):

            rows.append({
                "Rank": index,
                "Job Title": result.job_title,
                "TF-IDF (%)": round(result.tfidf_score, 2),
                "Semantic (%)": round(result.semantic_score, 2),
                "Skill Match (%)": (
                    round(result.skill_score, 2)
                    if result.skill_score is not None
                    else None
                ),
                "Final Score (%)": result.final_score,
                "Matched Skills": len(result.matched_skills),
                "Missing Skills": len(result.missing_skills)
            })

        return pd.DataFrame(rows)