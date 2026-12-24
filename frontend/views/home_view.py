"""Authenticated dashboard view for InterviewIQ."""

import streamlit as st

from frontend.state.session import get_current_user, logout, set_active_page

LUCIDE_FILE_TEXT = (
    '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" '
    'fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/>'
    '<path d="M14 2v4a2 2 0 0 0 2 2h4"/><path d="M10 9H8"/><path d="M16 13H8"/><path d="M16 17H8"/></svg>'
)

LUCIDE_MIC = (
    '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" '
    'fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M12 2a3 3 0 0 0-3 3v7a3 3 0 0 0 6 0V5a3 3 0 0 0-3-3Z"/>'
    '<path d="M19 10v2a7 7 0 0 1-14 0v-2"/><line x1="12" x2="12" y1="19" y2="22"/></svg>'
)

LUCIDE_BOOK_OPEN = (
    '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" '
    'fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M12 7v14"/><path d="M3 18a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1h5a4 4 0 0 1 4 4 4 4 0 0 1 4-4h5a1 1 0 0 1 1 1v13a1 1 0 0 1-1 1h-6a3 3 0 0 0-3 3 3 3 0 0 0-3-3z"/></svg>'
)

LUCIDE_BAR_CHART = (
    '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" '
    'fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M3 3v16a2 2 0 0 0 2 2h16"/><path d="M18 17V9"/><path d="M13 17V5"/><path d="M8 17v-3"/></svg>'
)


def _render_card_header(icon_svg: str, title: str, description: str) -> None:
    st.markdown(
        f"""
        <div class="feature-card-header">
            <span class="feature-icon-box">{icon_svg}</span>
        </div>
        <h4 style="margin:0 0 0.35rem 0; color:#0f172a; font-size:1.05rem; font-weight:600;">{title}</h4>
        <p style="margin:0 0 0.85rem 0; color:#64748b; font-size:0.88rem; line-height:1.45;">{description}</p>
        """,
        unsafe_allow_html=True,
    )


def render_home_view() -> None:
    """Render the main Dashboard view."""
    user = get_current_user() or {}
    display_name = user.get("name", "Candidate")

    _, action_col = st.columns([5, 1])
    with action_col:
        if st.button("Logout", key="top_logout_btn", use_container_width=True):
            logout()
            st.rerun()

    st.markdown(
        f"""
        <div class="hero-banner">
            <div class="hero-pill">Dashboard</div>
            <h1 class="hero-title">Welcome back, {display_name}</h1>
            <p class="hero-desc">
                Prepare for technical, HR, behavioural, and project-based interviews with personalised feedback.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col1, col2 = st.columns(2, gap="medium")
    with col1:
        with st.container(border=True):
            _render_card_header(
                LUCIDE_FILE_TEXT,
                "Candidate Profile & Resume",
                "Select your target job role and upload a PDF/DOCX resume for personalised interview prep.",
            )
            if st.button("Open Profile & Resume →", key="open_profile_resume_btn", type="primary", use_container_width=True):
                set_active_page("profile_resume")
                st.rerun()

        with st.container(border=True):
            _render_card_header(
                LUCIDE_MIC,
                "Adaptive Mock Interview",
                "Practise Technical, HR, Behavioural, and Project-based interviews via voice or text.",
            )

    with col2:
        with st.container(border=True):
            _render_card_header(
                LUCIDE_BOOK_OPEN,
                "Practice Questions",
                "Browse curated technical, HR, and behavioural practice questions by topic and difficulty.",
            )

        with st.container(border=True):
            _render_card_header(
                LUCIDE_BAR_CHART,
                "Performance Dashboard",
                "Track interview history, topic-wise strengths, knowledge gaps, and study plans.",
            )
