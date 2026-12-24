"""InterviewIQ — Version 1 (Frontend-Only: Login & Logout) Entry Point."""

from pathlib import Path

import streamlit as st

from frontend.components.navbar import render_navbar
from frontend.state.session import get_active_page, init_session_state, is_authenticated
from frontend.views.career_assistant_view import render_career_assistant_view
from frontend.views.home_view import render_home_view
from frontend.views.login_view import render_login_view
from frontend.views.mock_interview_view import render_mock_interview_view
from frontend.views.profile_resume_view import render_profile_resume_view
from frontend.views.reports_view import render_reports_view


def load_custom_css() -> None:
    """Inject custom CSS from frontend/styles/custom.css if present."""
    css_path = Path(__file__).parent / "frontend" / "styles" / "custom.css"
    if css_path.exists():
        st.markdown(
            f"<style>{css_path.read_text(encoding='utf-8')}</style>",
            unsafe_allow_html=True,
        )


def main() -> None:
    init_session_state()

    st.set_page_config(
        page_title="InterviewIQ",
        page_icon="IQ",
        layout="wide",
        initial_sidebar_state="expanded" if is_authenticated() else "collapsed",
    )

    load_custom_css()

    if is_authenticated():
        render_navbar()
        active_page = get_active_page()
        if active_page == "profile_resume":
            render_profile_resume_view()

        elif active_page == "career_assistant":
            render_career_assistant_view()

        elif active_page == "mock_interview":
            render_mock_interview_view()

        elif active_page == "reports":
            render_reports_view()

        else:
            render_home_view()
    else:
        render_login_view()


if __name__ == "__main__":
    main()
