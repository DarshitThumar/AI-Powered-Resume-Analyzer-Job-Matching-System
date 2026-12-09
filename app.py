import logging

import streamlit as st

from src.pipeline.resume_pipeline import ResumeAnalyzer
from src.analysis.job_ranker import JobRanker
from src.utils.exceptions import ResumeAnalyzerError


logging.basicConfig(level=logging.INFO)

logger = logging.getLogger(__name__)


st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)


@st.cache_resource
def load_analyzer():

    return ResumeAnalyzer()


st.title("AI-Powered Resume Analyzer")

st.write(
    "Analyze your resume, compare job descriptions "
    "and identify skill gaps."
)


with st.sidebar:

    st.header("About")

    st.write("Matching techniques:")

    st.write("• TF-IDF and Cosine Similarity")
    st.write("• Sentence Transformers")
    st.write("• Skill Gap Analysis")

    st.divider()

    st.caption(
        "Scores are similarity indicators, "
        "not hiring probabilities."
    )


uploaded_file = st.file_uploader(
    "Upload your resume",
    type=["pdf"]
)


number_of_jobs = st.number_input(
    "Number of jobs to compare",
    min_value=1,
    max_value=10,
    value=1
)


job_descriptions = []


with st.form("job_form"):

    for index in range(int(number_of_jobs)):

        st.subheader(f"Job {index + 1}")

        title = st.text_input(
            "Job Title",
            key=f"title_{index}"
        )

        description = st.text_area(
            "Job Description",
            height=180,
            key=f"description_{index}"
        )

        job_descriptions.append({
            "title": title,
            "description": description
        })

    submitted = st.form_submit_button(
        "Analyze Resume",
        type="primary",
        use_container_width=True
    )


if submitted:

    st.session_state.pop("analysis_results", None)

    if uploaded_file is None:

        st.error("Please upload your PDF resume.")

    elif any(
        not job["description"].strip()
        for job in job_descriptions
    ):

        st.error("Please enter all job descriptions.")

    else:

        try:

            with st.spinner("Analyzing your resume..."):

                analyzer = load_analyzer()

                resume, results = analyzer.analyze(
                    uploaded_file.getvalue(),
                    job_descriptions
                )

                st.session_state["analysis_results"] = (
                    resume,
                    results
                )

        except ResumeAnalyzerError as error:

            st.error(str(error))

        except Exception as error:

            logger.error(
                "Analysis failed: %s",
                type(error).__name__
            )

            st.error(
                "An unexpected error occurred. "
                "Check the application environment."
            )


if "analysis_results" in st.session_state:

    resume, results = st.session_state["analysis_results"]

    st.success("Resume analysis completed!")

    tab1, tab2, tab3 = st.tabs([
        "Resume Information",
        "Job Comparison",
        "Detailed Analysis"
    ])

    with tab1:

        st.subheader("Extracted Resume Information")

        col1, col2 = st.columns(2)

        with col1:

            st.write(
                "**Name:**",
                resume.name or "Not detected"
            )

            st.write(
                "**Email:**",
                resume.email or "Not detected"
            )

            st.write(
                "**Phone:**",
                resume.phone or "Not detected"
            )

        with col2:

            st.write(
                "**Education:**",
                ", ".join(resume.education)
                or "Not detected"
            )

            st.write(
                "**Experience mentioned:**",
                (
                    f"{resume.experience_years} years"
                    if resume.experience_years is not None
                    else "Not detected"
                )
            )

        st.subheader("Detected Skills")

        st.write(
            ", ".join(resume.skills)
            or "No skills detected"
        )

        st.metric(
            "Total Skills Detected",
            len(resume.skills)
        )

        with st.expander("View extracted resume text"):

            st.text(resume.text)


    with tab2:

        st.subheader("Ranked Job Opportunities")

        ranker = JobRanker()

        dataframe = ranker.to_dataframe(results)

        st.dataframe(
            dataframe,
            use_container_width=True,
            hide_index=True
        )

        chart_data = dataframe.copy()

        chart_data["Job"] = (
            chart_data["Rank"].astype(str)
            + ". "
            + chart_data["Job Title"]
        )

        st.bar_chart(
            chart_data.set_index("Job")[
                "Final Score (%)"
            ]
        )

        best_job = results[0]

        st.metric(
            f"Highest Match: {best_job.job_title}",
            f"{best_job.final_score:.2f}%"
        )

        st.download_button(
            "Download Job Comparison",
            dataframe.to_csv(index=False),
            file_name="job_comparison.csv",
            mime="text/csv"
        )


    with tab3:

        for index, result in enumerate(results, start=1):

            with st.expander(
                f"{index}. {result.job_title} — "
                f"{result.final_score:.2f}%",
                expanded=index == 1
            ):

                col1, col2, col3, col4 = st.columns(4)

                col1.metric(
                    "Final Score",
                    f"{result.final_score:.2f}%"
                )

                col2.metric(
                    "TF-IDF",
                    f"{result.tfidf_score:.2f}%"
                )

                col3.metric(
                    "Semantic",
                    f"{result.semantic_score:.2f}%"
                )

                col4.metric(
                    "Skill Match",
                    (
                        f"{result.skill_score:.2f}%"
                        if result.skill_score is not None
                        else "N/A"
                    )
                )

                st.progress(
                    result.final_score / 100
                )

                left, right = st.columns(2)

                with left:

                    st.subheader("Matched Skills")

                    for skill in result.matched_skills:

                        st.success(skill)

                    if not result.matched_skills:

                        st.info("No matched skills detected.")

                with right:

                    st.subheader("Missing Skills")

                    for skill in result.missing_skills:

                        st.warning(skill)

                    if not result.missing_skills:

                        st.info("No skill gaps detected.")

                st.subheader("Qualification Gaps")

                for gap in result.missing_qualifications:

                    st.warning(gap)

                if not result.missing_qualifications:

                    st.info(
                        "No qualification gaps detected "
                        "by the current rules."
                    )

                st.subheader("Recommendations")

                for recommendation in result.recommendations:

                    st.write(f"• {recommendation}")


    if st.button("Clear Resume and Results"):

        st.session_state.pop("analysis_results", None)

        st.rerun()