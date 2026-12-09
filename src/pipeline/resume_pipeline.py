from src.schemas import MatchResult

from src.parsers.pdf_parser import PDFParser
from src.parsers.resume_parser import ResumeParser
from src.parsers.job_parser import JobParser

from src.preprocessing.text_cleaner import TextCleaner

from src.matching.tfidf_matcher import TFIDFMatcher
from src.matching.semantic_matcher import SemanticMatcher
from src.matching.hybrid_matcher import HybridMatcher

from src.analysis.skill_gap import SkillGapAnalyzer
from src.analysis.recommender import Recommender
from src.analysis.job_ranker import JobRanker

from src.utils.exceptions import InvalidJobDescriptionError


class ResumeAnalyzer:

    def __init__(self):

        self.pdf_parser = PDFParser()
        self.resume_parser = ResumeParser()
        self.job_parser = JobParser()

        self.cleaner = TextCleaner()

        self.tfidf_matcher = TFIDFMatcher()
        self.semantic_matcher = SemanticMatcher()
        self.hybrid_matcher = HybridMatcher()

        self.skill_analyzer = SkillGapAnalyzer()
        self.recommender = Recommender()
        self.job_ranker = JobRanker()

    def analyze(
        self,
        pdf_bytes: bytes,
        job_descriptions: list[dict]
    ):

        if not job_descriptions:

            raise InvalidJobDescriptionError(
                "Provide at least one job description."
            )

        raw_text = self.pdf_parser.extract_from_bytes(
            pdf_bytes
        )

        resume = self.resume_parser.parse(raw_text)

        jobs = [
            self.job_parser.parse(
                job["title"],
                job["description"]
            )
            for job in job_descriptions
        ]

        cleaned_resume = self.cleaner.preprocess(
            resume.text
        )

        cleaned_jobs = [
            self.cleaner.preprocess(job.description)
            for job in jobs
        ]

        tfidf_scores = self.tfidf_matcher.match_many(
            cleaned_resume,
            cleaned_jobs
        )

        resume_embeddings = self.semantic_matcher.encode(
            self.cleaner.clean_text(resume.text)
        )

        results = []

        for job, tfidf_score in zip(jobs, tfidf_scores):

            job_embeddings = self.semantic_matcher.encode(
                self.cleaner.clean_text(job.description)
            )

            semantic_score = (
                self.semantic_matcher.match_embeddings(
                    resume_embeddings,
                    job_embeddings
                )
            )

            skill_gap = self.skill_analyzer.analyze(
                resume.skills,
                job.skills
            )

            final_score = self.hybrid_matcher.calculate(
                tfidf_score,
                semantic_score,
                skill_gap["skill_score"]
            )

            qualification_gaps = (
                self.recommender.qualification_gaps(
                    resume,
                    job
                )
            )

            recommendations = self.recommender.recommend(
                skill_gap["missing_skills"],
                qualification_gaps
            )

            result = MatchResult(
                job_title=job.title,

                tfidf_score=tfidf_score,
                semantic_score=semantic_score,
                skill_score=skill_gap["skill_score"],
                final_score=final_score,

                matched_skills=skill_gap["matched_skills"],
                missing_skills=skill_gap["missing_skills"],

                missing_qualifications=qualification_gaps,
                recommendations=recommendations
            )

            results.append(result)

        return resume, self.job_ranker.rank(results)