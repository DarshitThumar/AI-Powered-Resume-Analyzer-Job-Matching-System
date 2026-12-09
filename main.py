from pathlib import Path

from src.pipeline.resume_pipeline import ResumeAnalyzer
from src.analysis.job_ranker import JobRanker
from src.utils.exceptions import ResumeAnalyzerError


def main():

    resume_path = Path(
        "data/sample_resumes/resume.pdf"
    )

    job_path = Path(
        "data/sample_jobs/ml_engineer.txt"
    )

    try:

        pdf_bytes = resume_path.read_bytes()

        job_description = job_path.read_text(
            encoding="utf-8"
        )

        jobs = [
            {
                "title": "Junior ML Engineer",
                "description": job_description
            }
        ]

        analyzer = ResumeAnalyzer()

        resume, results = analyzer.analyze(
            pdf_bytes,
            jobs
        )

        print("\nRESUME INFORMATION")
        print("-" * 50)

        print("Name:", resume.name)
        print("Skills:", resume.skills)
        print("Education:", resume.education)

        print("\nJOB MATCHING RESULTS")
        print("-" * 50)

        ranker = JobRanker()

        print(
            ranker.to_dataframe(results)
            .to_string(index=False)
        )

        for result in results:

            print("\nJob:", result.job_title)
            print("Final Score:", result.final_score)
            print("Matched Skills:", result.matched_skills)
            print("Missing Skills:", result.missing_skills)

            print("\nRecommendations:")

            for recommendation in result.recommendations:

                print("-", recommendation)

    except (ResumeAnalyzerError, OSError) as error:

        print("Error:", error)


if __name__ == "__main__":

    main()