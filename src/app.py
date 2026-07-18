import streamlit as st

from pipeline.resume_processor import ResumeProcessor
from common.config import Settings
from common.types import AnalysisResult


PAGE_STYLE = """
<style>
    .stApp {
        background: linear-gradient(180deg, #f1f5ff 0%, #ffffff 60%);
        color: #1f2937;
    }

    .app-card {
        background: #ffffff;
        border-radius: 24px;
        padding: 28px 32px;
        box-shadow: 0 20px 60px rgba(15, 23, 42, 0.08);
        border: 1px solid rgba(148, 163, 184, 0.16);
    }

    .section-title {
        color: #111827;
        font-size: 24px;
        font-weight: 700;
        margin-bottom: 12px;
    }

    .subtle-text {
        color: #4b5563;
    }

    .badge {
        background: #eef2ff;
        color: #3730a3;
        padding: 6px 12px;
        border-radius: 999px;
        font-size: 13px;
        display: inline-block;
        margin-right: 6px;
        margin-bottom: 6px;
    }

    .result-bullet {
        margin-bottom: 8px;
    }
</style>
"""


def render_sidebar() -> None:
    st.sidebar.markdown("## Resume Insights")
    st.sidebar.write(
        "Upload your resume in PDF or DOCX format, then let the AI provide a clear score, strengths, and improvement guidance."
    )
    st.sidebar.markdown("---")
    st.sidebar.markdown("#### Why this helps")
    st.sidebar.markdown(
        "- Quickly identify resume gaps\n- Highlight keywords hiring managers want\n- Get actionable wording tips"
    )
    st.sidebar.markdown("---")
    st.sidebar.markdown("#### Notes")
    st.sidebar.markdown(
        "Make sure your resume is formatted cleanly and has clearly separated sections for experience, education, and skills."
    )


def render_analysis(analysis: AnalysisResult) -> None:
    st.markdown("<div class='app-card'>", unsafe_allow_html=True)
    st.markdown("<div class='section-title'>Analysis Summary</div>", unsafe_allow_html=True)

    score_col, skills_col, rec_col = st.columns([1, 1, 1])
    score_col.metric("Overall score", f"{analysis.overall_score}/100")
    skills_col.metric("Skills found", len(analysis.skills))
    rec_col.metric("Recommendations", len(analysis.recommendations))

    st.markdown("<div style='margin-top: 20px;'></div>", unsafe_allow_html=True)
    cols = st.columns(2)
    with cols[0]:
        st.markdown("### Strengths")
        for item in analysis.strengths:
            st.markdown(f"<div class='result-bullet'>• {item}</div>", unsafe_allow_html=True)
    with cols[1]:
        st.markdown("### Opportunities")
        for item in analysis.opportunities:
            st.markdown(f"<div class='result-bullet'>• {item}</div>", unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### Extracted Skills")
    st.write(", ".join(analysis.skills) if analysis.skills else "No skills identified.")

    st.markdown("### Recommendations")
    for item in analysis.recommendations:
        st.markdown(f"<div class='result-bullet'>• {item}</div>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)


def main() -> None:
    st.set_page_config(
        page_title="AI Resume Analyzer",
        page_icon="📄",
        layout="wide",
    )
    st.markdown(PAGE_STYLE, unsafe_allow_html=True)

    settings = Settings()
    processor = ResumeProcessor(settings=settings)

    render_sidebar()

    header_col, intro_col = st.columns([2, 1])
    with header_col:
        st.markdown("# AI Resume Analyzer")
        st.markdown(
            "Use AI to audit your resume, surface your strongest points, and get bulletproof suggestions to improve your profile."
        )
        st.markdown(
            "<div class='badge'>Fast feedback</div>"
            "<div class='badge'>PDF / DOCX ready</div>"
            "<div class='badge'>AI-backed insights</div>",
            unsafe_allow_html=True,
        )

    with intro_col:
        st.markdown("<div class='app-card'>", unsafe_allow_html=True)
        st.markdown("### Ready to upgrade your resume")
        st.write(
            "Upload a resume file and receive a polished analysis backed by modern AI evaluation criteria."
        )
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("---")

    upload_col, empty_col = st.columns([2, 1])
    with upload_col:
        uploaded_file = st.file_uploader("Upload your resume", type=["pdf", "docx"])
        if uploaded_file is not None:
            with st.spinner("Analyzing resume..."):
                analysis = processor.analyze_resume(uploaded_file)
            render_analysis(analysis)
    with empty_col:
        st.markdown("<div class='app-card'>", unsafe_allow_html=True)
        st.markdown("### How to use")
        st.markdown("1. Upload a PDF or DOCX resume.")
        st.markdown("2. Let the AI scan your format, skills, and messaging.")
        st.markdown("3. Review strengths, opportunities, and recommendations.")
        st.markdown("</div>", unsafe_allow_html=True)


if __name__ == "__main__":
    main()
