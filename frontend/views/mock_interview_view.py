import streamlit as st


def render_mock_interview_view() -> None:
    """Render the Mock Interview page."""

    st.title("🎙️ Mock Interview")
    st.write("Practice interviews based on your target job role.")

    st.info(
        "The Mock Interview module is under development. "
        "Interview questions, answer evaluation, and speech analytics "
        "will be integrated here."
    )
