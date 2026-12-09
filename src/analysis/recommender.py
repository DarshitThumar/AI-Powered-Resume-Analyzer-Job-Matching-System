from src.schemas import Resume, Job


class Recommender:

    def qualification_gaps(
        self,
        resume: Resume,
        job: Job
    ) -> list[str]:

        gaps = []

        degree_levels = {
            "Diploma": 1,
            "Bachelor's Degree": 2,
            "Master's Degree": 3,
            "PhD": 4
        }

        resume_level = max(
            [
                degree_levels.get(degree, 0)
                for degree in resume.education
            ],
            default=0
        )

        if job.education:

            required_level = min(
                degree_levels.get(degree, 0)
                for degree in job.education
            )

            if resume_level < required_level:

                gaps.append(
                    "Requested education level "
                    "not detected in resume."
                )

        if job.experience_years is not None:

            if resume.experience_years is None:

                gaps.append(
                    "Years of experience not detected."
                )

            elif resume.experience_years < job.experience_years:

                gaps.append(
                    f"Job mentions {job.experience_years} "
                    f"years of experience; resume mentions "
                    f"{resume.experience_years} years."
                )

        for certification in job.certifications:

            if certification not in resume.certifications:

                gaps.append(
                    f"Certification not detected: {certification}"
                )

        return gaps

    def recommend(
        self,
        missing_skills: list[str],
        qualification_gaps: list[str]
    ) -> list[str]:

        recommendations = []

        for skill in missing_skills:

            recommendations.append(
                f"Learn or demonstrate {skill} "
                "through practical projects."
            )

        if qualification_gaps:

            recommendations.append(
                "Review the qualification requirements "
                "and add relevant evidence if applicable."
            )

        if not recommendations:

            recommendations.append(
                "No gaps detected by the current rules. "
                "Tailor your project descriptions to the job."
            )

        return recommendations