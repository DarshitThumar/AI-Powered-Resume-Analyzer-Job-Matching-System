class SkillGapAnalyzer:

    def analyze(
        self,
        resume_skills: list[str],
        job_skills: list[str]
    ) -> dict:

        resume_set = set(resume_skills)
        job_set = set(job_skills)

        matched = resume_set.intersection(job_set)

        missing = job_set.difference(resume_set)

        additional = resume_set.difference(job_set)

        if job_set:

            score = len(matched) / len(job_set) * 100

        else:
            score = None

        return {
            "matched_skills": sorted(matched),
            "missing_skills": sorted(missing),
            "additional_skills": sorted(additional),
            "skill_score": score
        }