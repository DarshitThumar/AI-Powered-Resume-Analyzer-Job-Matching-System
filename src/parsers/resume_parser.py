import re

from src.schemas import Resume

from src.extraction.skill_extractor import SkillExtractor

from src.extraction.qualification_extractor import (
    QualificationExtractor
)


class ResumeParser:

    def __init__(self):

        self.skill_extractor = SkillExtractor()
        self.qualification_extractor = QualificationExtractor()

    def extract_email(self, text: str) -> str:

        match = re.search(
            r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
            text
        )

        return match.group() if match else ""

    def extract_phone(self, text: str) -> str:

        match = re.search(
            r"(?<!\d)(?:\+91[\s-]?)?[6-9]\d{9}(?!\d)",
            text
        )

        return match.group() if match else ""

    def extract_name(self, text: str) -> str:

        ignored = {
            "resume",
            "curriculum vitae",
            "cv",
            "profile"
        }

        lines = text.splitlines()

        for line in lines[:5]:

            line = line.strip()

            if line.lower() in ignored:
                continue

            if 2 <= len(line.split()) <= 4:

                if all(
                    word.replace("-", "").isalpha()
                    for word in line.split()
                ):
                    return line

        return ""

    def parse(self, text: str) -> Resume:

        return Resume(
            text=text,

            name=self.extract_name(text),
            email=self.extract_email(text),
            phone=self.extract_phone(text),

            skills=self.skill_extractor.extract(text),

            education=(
                self.qualification_extractor
                .extract_education(text)
            ),

            certifications=(
                self.qualification_extractor
                .extract_certifications(text)
            ),

            experience_years=(
                self.qualification_extractor
                .extract_experience(text)
            )
        )