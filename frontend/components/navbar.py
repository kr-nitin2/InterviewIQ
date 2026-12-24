"""Navigation sidebar and logout controls for authenticated views."""

import streamlit as st

from frontend.state.session import (
    get_active_page,
    get_current_user,
    logout,
    set_active_page,
)

LUCIDE_DASHBOARD = (
    '<svg xmlns="http://www.w3.org/2000/svg" width="17" height="17" viewBox="0 0 24 24" '
    'fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
    '<rect width="7" height="9" x="3" y="3" rx="1"/><rect width="7" height="5" x="14" y="3" rx="1"/>'
    '<rect width="7" height="9" x="14" y="12" rx="1"/><rect width="7" height="5" x="3" y="16" rx="1"/></svg>'
)

LUCIDE_USER = (
    '<svg xmlns="http://www.w3.org/2000/svg" width="17" height="17" viewBox="0 0 24 24" '
    'fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
    '<circle cx="12" cy="8" r="5"/><path d="M20 21a8 8 0 0 0-16 0"/></svg>'
)

LUCIDE_MIC = (
    '<svg xmlns="http://www.w3.org/2000/svg" width="17" height="17" viewBox="0 0 24 24" '
    'fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M12 2a3 3 0 0 0-3 3v7a3 3 0 0 0 6 0V5a3 3 0 0 0-3-3Z"/>'
    '<path d="M19 10v2a7 7 0 0 1-14 0v-2"/><line x1="12" x2="12" y1="19" y2="22"/></svg>'
)

LUCIDE_CHART = (
    '<svg xmlns="http://www.w3.org/2000/svg" width="17" height="17" viewBox="0 0 24 24" '
    'fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M3 3v16a2 2 0 0 0 2 2h16"/><path d="M18 17V9"/><path d="M13 17V5"/><path d="M8 17v-3"/></svg>'
)


def render_navbar() -> None:
    """Render dark SaaS sidebar with Dashboard navigation, user card, and Logout."""
    user = get_current_user() or {}
    display_name = user.get("name", "User")
    username = user.get("username", "")
    role = user.get("role", "Candidate")
    initials = "".join(part[0].upper() for part in display_name.split()[:2]) or "U"
    active_page = get_active_page()

    dash_cls = (
        "nav-item nav-item-active"
        if active_page == "dashboard"
        else "nav-item nav-item-muted"
    )
    profile_cls = (
        "nav-item nav-item-active"
        if active_page == "profile_resume"
        else "nav-item nav-item-muted"
    )

    with st.sidebar:
        st.markdown(
            """
            <div class="sidebar-brand">
                <div class="sidebar-logo">IQ</div>
                <div>
                    <div class="sidebar-brand-name">InterviewIQ</div>
                    <div class="sidebar-brand-tag">AI Interview Platform</div>
                </div>
            </div>
            <div class="sidebar-section-label">Menu</div>
            """,
            unsafe_allow_html=True,
        )

        if st.button("Dashboard", key="nav_dashboard_btn", use_container_width=True):
            set_active_page("dashboard")
            st.rerun()

        if st.button(
            "Profile & Resume", key="nav_profile_btn", use_container_width=True
        ):
            set_active_page("profile_resume")
            st.rerun()

        if st.button(
            "AI Career Assistant", key="nav_assistant_btn", use_container_width=True
        ):
            set_active_page("career_assistant")
            st.rerun()

        if st.button(
            "Mock Interview", key="nav_mock_interview_btn", use_container_width=True
        ):
            set_active_page("mock_interview")
            st.rerun()

        if st.button("Reports", key="nav_reports_btn", use_container_width=True):
            set_active_page("reports")
            st.rerun()

        st.write("")
        st.write("")
        st.markdown(
            '<div class="sidebar-section-label">Account</div>', unsafe_allow_html=True
        )
        st.markdown(
            f"""
            <div class="sidebar-user-card">
                <div class="user-avatar">{initials}</div>
                <div>
                    <div class="user-meta-name">{display_name}</div>
                    <div class="user-meta-role">{role} · {username}</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        if st.button("Logout", key="sidebar_logout_btn", use_container_width=True):
            logout()
            st.rerun()
