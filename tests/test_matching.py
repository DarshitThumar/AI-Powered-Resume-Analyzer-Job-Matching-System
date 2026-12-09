import pytest

from src.matching.tfidf_matcher import TFIDFMatcher
from src.matching.hybrid_matcher import HybridMatcher
from src.analysis.skill_gap import SkillGapAnalyzer
from src.extraction.skill_extractor import SkillExtractor


def test_identical_text():

    matcher = TFIDFMatcher()

    score = matcher.match(
        "Python Machine Learning SQL",
        "Python Machine Learning SQL"
    )

    assert score == pytest.approx(100)


def test_different_text():

    matcher = TFIDFMatcher()

    score = matcher.match(
        "Python Machine Learning",
        "Cooking Gardening"
    )

    assert score == pytest.approx(0)


def test_skill_gap():

    analyzer = SkillGapAnalyzer()

    result = analyzer.analyze(
        ["Python", "SQL"],
        ["Python", "SQL", "Docker"]
    )

    assert result["matched_skills"] == [
        "Python", "SQL"
    ]

    assert result["missing_skills"] == [
        "Docker"
    ]

    assert result["skill_score"] == pytest.approx(
        66.666666
    )


def test_no_job_skills():

    analyzer = SkillGapAnalyzer()

    result = analyzer.analyze(
        ["Python"],
        []
    )

    assert result["skill_score"] is None


def test_hybrid_score():

    matcher = HybridMatcher()

    score = matcher.calculate(
        tfidf_score=70,
        semantic_score=80,
        skill_score=90
    )

    assert score == pytest.approx(80)


def test_hybrid_without_skills():

    matcher = HybridMatcher()

    score = matcher.calculate(
        tfidf_score=70,
        semantic_score=80,
        skill_score=None
    )

    assert score == pytest.approx(75.71)


def test_skill_aliases():

    extractor = SkillExtractor()

    skills = extractor.extract(
        "Python, sklearn, natural language processing"
    )

    assert "Python" in skills
    assert "Scikit-learn" in skills
    assert "NLP" in skills


def test_special_character_skills():

    extractor = SkillExtractor()

    skills = extractor.extract(
        "Experience with C++ and C#"
    )

    assert "C++" in skills
    assert "C#" in skills
    assert "C" not in skills