from dataclasses import dataclass, field


@dataclass
class Resume:
    text: str
    name: str = ""
    email: str = ""
    phone: str = ""

    skills: list[str] = field(default_factory=list)
    education: list[str] = field(default_factory=list)
    certifications: list[str] = field(default_factory=list)

    experience_years: int | None = None


@dataclass
class Job:
    title: str
    description: str

    skills: list[str] = field(default_factory=list)
    education: list[str] = field(default_factory=list)
    certifications: list[str] = field(default_factory=list)

    experience_years: int | None = None


@dataclass
class MatchResult:
    job_title: str

    tfidf_score: float
    semantic_score: float
    skill_score: float | None
    final_score: float

    matched_skills: list[str]
    missing_skills: list[str]

    missing_qualifications: list[str]
    recommendations: list[str]