import numpy as np

from sentence_transformers import SentenceTransformer

from config import SEMANTIC_MODEL
from src.utils.exceptions import ModelLoadingError


class SemanticMatcher:

    def __init__(self):

        try:
            self.model = SentenceTransformer(
                SEMANTIC_MODEL
            )

        except Exception as error:

            raise ModelLoadingError(
                "Unable to load semantic matching model."
            ) from error

    def chunk_text(
        self,
        text: str,
        chunk_size: int = 180,
        overlap: int = 30
    ) -> list[str]:

        tokenizer = self.model.tokenizer

        tokens = tokenizer.encode(
            text,
            add_special_tokens=False
        )

        if not tokens:
            return [""]

        chunk_size = min(
            chunk_size,
            self.model.max_seq_length - 2
        )

        step = max(1, chunk_size - overlap)

        chunks = []

        for start in range(0, len(tokens), step):

            chunk = tokens[start:start + chunk_size]

            chunks.append(
                tokenizer.decode(
                    chunk,
                    skip_special_tokens=True
                )
            )

            if start + chunk_size >= len(tokens):
                break

        return chunks

    def encode(self, text: str):

        chunks = self.chunk_text(text)

        return self.model.encode(
            chunks,
            normalize_embeddings=True,
            show_progress_bar=False
        )

    def match_embeddings(
        self,
        resume_embeddings,
        job_embeddings
    ) -> float:

        similarities = np.matmul(
            job_embeddings,
            resume_embeddings.T
        )

        best_matches = np.max(
            similarities,
            axis=1
        )

        score = float(np.mean(best_matches))

        return float(np.clip(score, 0, 1) * 100)

    def match(
        self,
        resume_text: str,
        job_text: str
    ) -> float:

        resume_embeddings = self.encode(resume_text)

        job_embeddings = self.encode(job_text)

        return self.match_embeddings(
            resume_embeddings,
            job_embeddings
        )