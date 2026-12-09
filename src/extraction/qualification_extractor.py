import re


class QualificationExtractor:

    EDUCATION_PATTERNS = {
        "Bachelor's Degree": (
            r"\b(?:b\.?\s?tech|b\.?\s?e\.?|"
            r"bachelor(?:'s)?|b\.?\s?sc|bca)\b"
        ),
        "Master's Degree": (
            r"\b(?:m\.?\s?tech|m\.?\s?e\.?|"
            r"master(?:'s)?|mca|m\.?\s?sc|mba)\b"
        ),
        "PhD": r"\b(?:ph\.?d\.?|doctorate)\b",
        "Diploma": r"\bdiploma\b"
    }

    CERTIFICATIONS = [
        "AWS Certified",
        "Azure Fundamentals",
        "Google Cloud Certified",
        "TensorFlow Developer Certificate",
        "Oracle Certified",
        "Cisco Certified"
    ]

    def extract_education(self, text: str) -> list[str]:

        results = []

        for degree, pattern in self.EDUCATION_PATTERNS.items():

            if re.search(pattern, text, re.IGNORECASE):
                results.append(degree)

        return results

    def extract_certifications(self, text: str) -> list[str]:

        return [
            certification
            for certification in self.CERTIFICATIONS
            if certification.lower() in text.lower()
        ]

    def extract_experience(self, text: str) -> int | None:

        matches = re.findall(
            r"\b(\d{1,2})(?:\s*[-–]\s*\d{1,2})?"
            r"\s*\+?\s*years?\b",
            text,
            re.IGNORECASE
        )

        if not matches:
            return None

        return max(int(value) for value in matches)