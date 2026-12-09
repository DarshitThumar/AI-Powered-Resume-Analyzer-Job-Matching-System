
# 🚀 AI-Powered Resume Analyzer & Job Matching System

<div align="center">

![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![NLP](https://img.shields.io/badge/NLP-Natural%20Language%20Processing-blue?style=for-the-badge)
![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white)
![Status](https://img.shields.io/badge/Status-In%20Development-orange?style=for-the-badge)

**Intelligent resume analysis, semantic job matching, and personalized skill gap recommendations.**

</div>

---

## 📌 Overview

The AI-Powered Resume Analyzer & Job Matching System is an intelligent application that uses Natural Language Processing (NLP) and Machine Learning techniques to analyze resumes, compare job descriptions, and identify suitable job opportunities.

The system combines traditional keyword-based matching with transformer-based semantic similarity to evaluate resume-job compatibility.

It also identifies missing technical skills and qualifications and provides personalized recommendations to help candidates improve their job readiness.

---

## 🎯 Problem Statement

Job seekers often face difficulties in:

- Understanding whether their resume matches a job description.
- Identifying missing technical skills.
- Comparing multiple job opportunities.
- Understanding job-specific qualifications.
- Improving their resumes according to industry requirements.

This project addresses these challenges through an automated resume analysis and job matching system.

---

## ✨ Key Features

| Feature | Description |
|---|---|
| 📄 PDF Resume Parsing | Extract text from PDF resumes |
| 👤 Resume Information | Extract name, email, phone and qualifications |
| 🧹 Text Preprocessing | Text normalization, tokenization and lemmatization |
| 🛠️ Skill Extraction | Identify technical skills and skill aliases |
| 📊 TF-IDF Matching | Calculate keyword-based similarity |
| 🧠 Semantic Matching | Compare contextual meaning using sentence embeddings |
| 🎯 Hybrid Scoring | Combine keyword, semantic and skill matching |
| 🔍 Skill Gap Analysis | Identify matched and missing skills |
| 🎓 Qualification Analysis | Identify missing education, experience and certifications |
| 💡 Recommendations | Suggest skills and qualifications for improvement |
| 🏆 Job Ranking | Rank multiple jobs based on compatibility |
| 📈 Interactive Dashboard | Visualize analysis using Streamlit |
| 📥 CSV Export | Download job comparison results |
| 🧪 Automated Testing | Validate core functionality using Pytest |

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[Upload PDF Resume] --> B[PDF Text Extraction]
    C[Enter Job Descriptions] --> D[Job Description Parsing]

    B --> E[Resume Parsing]
    E --> F[Text Preprocessing]
    D --> G[Job Text Preprocessing]

    F --> H[TF-IDF Matching]
    G --> H

    F --> I[Semantic Matching]
    G --> I

    E --> J[Skill Extraction]
    D --> K[Required Skill Extraction]

    J --> L[Skill Gap Analysis]
    K --> L

    H --> M[Hybrid Matching Score]
    I --> M
    L --> M

    M --> N[Job Ranking]
    L --> O[Recommendations]
    E --> P[Qualification Analysis]
    D --> P
    P --> O

    N --> Q[Streamlit Dashboard]
    O --> Q
    Q --> R[Download Results]
```

---

## ⚙️ Matching Methodology

The system uses three complementary matching techniques.

### 1. TF-IDF and Cosine Similarity

Converts resume and job description text into numerical vectors and calculates keyword-based similarity.

### 2. Semantic Similarity

Uses a pretrained Sentence Transformer model to generate contextual embeddings and compare the meaning of resume and job description content.

**Model:** `all-MiniLM-L6-v2`

### 3. Skill Matching

Calculates the percentage of detected job skills present in the resume.

```text
Skill Score = (Matched Skills / Job Skills) × 100
```

### Hybrid Matching Score

The initial scoring configuration is:

| Matching Technique | Weight |
|---|---:|
| TF-IDF Similarity | 30% |
| Semantic Similarity | 40% |
| Skill Matching | 30% |

```text
Final Score =
    (0.30 × TF-IDF Score)
  + (0.40 × Semantic Score)
  + (0.30 × Skill Score)
```

When no job skills are detected, the available similarity weights are normalized.

The score represents estimated resume-job compatibility, not the probability of being hired.

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Machine Learning | Scikit-learn |
| Natural Language Processing | NLTK, spaCy |
| Text Vectorization | TF-IDF |
| Similarity Measurement | Cosine Similarity |
| Semantic Embeddings | Sentence Transformers |
| Deep Learning Backend | PyTorch |
| Data Processing | Pandas, NumPy |
| PDF Processing | PyMuPDF |
| Frontend | Streamlit |
| Testing | Pytest |
| Version Control | Git, GitHub |
| Development Environment | Ubuntu / WSL |

---

## 📂 Project Structure

```text
AI-Resume-Analyzer/
│
├── app.py
├── main.py
├── config.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   ├── skills.json
│   ├── skill_aliases.json
│   ├── sample_resumes/
│   └── sample_jobs/
│       └── ml_engineer.txt
│
├── src/
│   ├── __init__.py
│   ├── schemas.py
│   │
│   ├── parsers/
│   │   ├── __init__.py
│   │   ├── pdf_parser.py
│   │   ├── resume_parser.py
│   │   └── job_parser.py
│   │
│   ├── preprocessing/
│   │   ├── __init__.py
│   │   └── text_cleaner.py
│   │
│   ├── extraction/
│   │   ├── __init__.py
│   │   ├── skill_extractor.py
│   │   └── qualification_extractor.py
│   │
│   ├── matching/
│   │   ├── __init__.py
│   │   ├── tfidf_matcher.py
│   │   ├── semantic_matcher.py
│   │   └── hybrid_matcher.py
│   │
│   ├── analysis/
│   │   ├── __init__.py
│   │   ├── skill_gap.py
│   │   ├── job_ranker.py
│   │   └── recommender.py
│   │
│   ├── pipeline/
│   │   ├── __init__.py
│   │   └── resume_pipeline.py
│   │
│   └── utils/
│       ├── __init__.py
│       └── exceptions.py
│
└── tests/
    ├── test_pdf_parser.py
    └── test_matching.py
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.12 recommended
- Git
- Internet connection for initial model downloads

### 1. Clone the Repository

```bash
git clone https://github.com/DarshitThumar/AI-Powered-Resume-Analyzer-Job-Matching-System.git

cd AI-Powered-Resume-Analyzer-Job-Matching-System
```

### 2. Create a Virtual Environment

#### Ubuntu / Linux / WSL

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

#### Windows PowerShell

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 4. Download spaCy English Model

```bash
python -m spacy download en_core_web_sm
```

### 5. Verify Dependencies

```bash
python -m pip check
```

### 6. Run the Application

```bash
python -m streamlit run app.py
```

Open the application in your browser:

```text
http://localhost:8501
```

The Sentence Transformer model is downloaded automatically during its first initialization.

---

## 📖 How to Use

1. Launch the Streamlit application.
2. Upload a text-based PDF resume.
3. Select the number of jobs to compare.
4. Enter job titles and descriptions.
5. Start the resume analysis.
6. View individual matching scores.
7. Explore matched and missing skills.
8. Review qualification gaps and recommendations.
9. Compare ranked job opportunities.
10. Download the comparison results.

---

## 📊 Example Output

The following results are illustrative.

| Job Role | TF-IDF | Semantic | Skills | Final Score |
|---|---:|---:|---:|---:|
| Machine Learning Engineer | 80% | 90% | 85% | 85.50% |
| NLP Engineer | 75% | 85% | 80% | 80.50% |
| Data Analyst | 60% | 70% | 65% | 65.50% |
| Civil Engineer | 5% | 15% | 0% | 7.50% |

### Example Skill Gap Analysis

**Matched Skills**

- Python
- Pandas
- NumPy
- Scikit-learn
- Machine Learning

**Missing Skills**

- Docker
- AWS
- Kubernetes
- MLflow

**Recommendations**

- Learn containerization using Docker.
- Explore cloud-based ML deployment.
- Build practical MLOps projects.

---

## 🧪 Testing

The project uses Pytest for automated unit testing.

Run all tests:

```bash
python -m pytest -v
```

Run PDF parser tests:

```bash
python -m pytest tests/test_pdf_parser.py -v
```

Run matching tests:

```bash
python -m pytest tests/test_matching.py -v
```

### Testing Coverage Areas

- Valid PDF extraction
- Missing PDF files
- Invalid file extensions
- Corrupted PDFs
- Empty PDFs
- TF-IDF similarity
- Skill extraction and aliases
- Skill gap calculation
- Hybrid score calculation

---

## 🔒 Privacy

Resume files may contain sensitive personal information.

- Avoid committing personal resumes to GitHub.
- Keep credentials and environment files outside version control.
- Use anonymized resumes for demonstrations.
- Review data handling before public deployment.

---

## ⚠️ Current Limitations

- Scanned PDFs require additional OCR support.
- Skill extraction depends on the predefined skill dictionary.
- Qualification extraction uses rule-based techniques.
- Required and preferred skills are not fully distinguished.
- Similarity scores do not guarantee recruitment outcomes.
- Matching weights require evaluation on labeled resume-job datasets.

---

## 👨‍💻 Author

**Darshit Thumar**

AI & Machine Learning Enthusiast

PGCP in Artificial Intelligence — C-DAC

[![GitHub](https://img.shields.io/badge/GitHub-DarshitThumar-181717?style=for-the-badge&logo=github)](https://github.com/DarshitThumar)

---

<div align="center">

⭐ If you find this project useful, consider starring the repository.

**Built with Python, Machine Learning and Natural Language Processing.**

</div>
