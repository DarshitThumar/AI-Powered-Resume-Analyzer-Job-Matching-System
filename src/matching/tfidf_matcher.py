from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class TFIDFMatcher:

    def match_many(
        self,
        resume_text: str,
        job_texts: list[str]
    ) -> list[float]:

        if not job_texts:
            return []

        documents = [resume_text] + job_texts

        vectorizer = TfidfVectorizer(
            ngram_range=(1, 2),
            token_pattern=r"(?u)\b\w[\w+#.-]*"
        )

        try:
            vectors = vectorizer.fit_transform(documents)

        except ValueError:
            return [0.0] * len(job_texts)

        similarities = cosine_similarity(
            vectors[0:1],
            vectors[1:]
        )[0]

        return [
            float(score * 100)
            for score in similarities
        ]

    def match(
        self,
        resume_text: str,
        job_text: str
    ) -> float:

        return self.match_many(
            resume_text,
            [job_text]
        )[0]