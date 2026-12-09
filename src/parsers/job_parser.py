from src.schemas import Job

from src.extraction.skill_extractor import SkillExtractor

from src.extraction.qualification_extractor import (
    QualificationExtractor
)

from src.utils.exceptions import InvalidJobDescriptionError


class JobParser:

    def __init__(self):

        self.skill_extractor = SkillExtractor()
        self.qualification_extractor = QualificationExtractor()

    def parse(self, title: str, description: str) -> Job:

        if not description.strip():

            raise InvalidJobDescriptionError(
                "Job description cannot be empty."
            )

        return Job(
            title=title.strip() or "Untitled Job",

            description=description.strip(),

            skills=self.skill_extractor.extract(description),

            education=(
                self.qualification_extractor
                .extract_education(description)
            ),

            certifications=(
                self.qualification_extractor
                .extract_certifications(description)
            ),

            experience_years=(
                self.qualification_extractor
                .extract_experience(description)
            )
        )