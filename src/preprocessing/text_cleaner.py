import re
import unicodedata

import spacy

from nltk.stem import SnowballStemmer

from config import SPACY_MODEL
from src.utils.exceptions import ModelLoadingError


class TextCleaner:

    def __init__(self):

        try:
            self.nlp = spacy.load(
                SPACY_MODEL,
                disable=["ner", "parser"]
            )

        except OSError as error:
            raise ModelLoadingError(
                "Install the spaCy English model."
            ) from error

        self.stemmer = SnowballStemmer("english")

    def normalize(self, text: str) -> str:

        text = unicodedata.normalize("NFKC", text)

        text = text.replace("\u200b", "")

        text = re.sub(r"\s+", " ", text)

        return text.strip()

    def clean_text(self, text: str) -> str:

        text = self.normalize(text)

        text = re.sub(
            r"https?://\S+|www\.\S+",
            " ",
            text
        )

        text = re.sub(
            r"\S+@\S+\.\S+",
            " ",
            text
        )

        return self.normalize(text)

    def preprocess(
        self,
        text: str,
        use_stemming: bool = False
    ) -> str:

        text = self.clean_text(text)

        doc = self.nlp(text)

        tokens = []

        for token in doc:

            if token.is_stop:
                continue

            if token.is_space or token.is_punct:
                continue

            word = token.lemma_.lower().strip()

            if not word:
                continue

            if use_stemming and word.isalpha():
                word = self.stemmer.stem(word)

            tokens.append(word)

        return " ".join(tokens)