import streamlit as st


def render_reports_view() -> None:
    """Render the Reports page."""

    st.title("📊 Interview Performance Reports")

    st.write(
        "Review your interview performance, identify knowledge gaps, "
        "and track your improvement."
    )

    st.info(
        "The Reports module is under development. "
        "Interview scores, performance charts, and personalised "
        "feedback will be integrated here."
    )
