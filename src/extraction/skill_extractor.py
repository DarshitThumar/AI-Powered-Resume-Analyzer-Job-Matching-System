import json
import re
import unicodedata

from config import SKILLS_PATH, SKILL_ALIASES_PATH


class SkillExtractor:

    def __init__(self):

        with open(SKILLS_PATH, encoding="utf-8") as file:
            self.skill_categories = json.load(file)

        with open(SKILL_ALIASES_PATH, encoding="utf-8") as file:
            self.aliases = json.load(file)

        self.skills = {}

        for category in self.skill_categories.values():

            for skill in category:
                self.skills[skill.lower()] = skill

        for alias, canonical in self.aliases.items():
            self.skills[alias.lower()] = canonical

        self.patterns = []

        for term, canonical in self.skills.items():

            pattern = re.compile(
                rf"(?<![\w+#]){re.escape(term)}(?![\w+#])",
                re.IGNORECASE
            )

            self.patterns.append((pattern, canonical))

    def extract(self, text: str) -> list[str]:

        text = unicodedata.normalize("NFKC", text)
        text = re.sub(r"\s+", " ", text)

        found_skills = set()

        for pattern, canonical in self.patterns:

            if pattern.search(text):
                found_skills.add(canonical)

        return sorted(found_skills, key=str.lower)