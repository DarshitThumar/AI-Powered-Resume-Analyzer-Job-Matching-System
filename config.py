from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data"

SKILLS_PATH = DATA_DIR / "skills.json"
SKILL_ALIASES_PATH = DATA_DIR / "skill_aliases.json"

SPACY_MODEL = "en_core_web_sm"

SEMANTIC_MODEL = "all-MiniLM-L6-v2"

TFIDF_WEIGHT = 0.30
SEMANTIC_WEIGHT = 0.40
SKILL_WEIGHT = 0.30

MAX_PDF_SIZE_MB = 10