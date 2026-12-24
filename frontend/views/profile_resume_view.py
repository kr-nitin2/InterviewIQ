"""Candidate Profile & Resume upload form view (UI only)."""

import streamlit as st

from frontend.state.session import get_current_user, logout, set_active_page


def render_profile_resume_view() -> None:
    """Render the Candidate Profile & Resume Upload form."""
    user = get_current_user() or {}

    nav_col, _, logout_col = st.columns([1.6, 3.4, 1])
    with nav_col:
        if st.button("← Back to Dashboard", key="back_to_dashboard_btn", use_container_width=True):
            set_active_page("dashboard")
            st.rerun()
    with logout_col:
        if st.button("Logout", key="profile_logout_btn", use_container_width=True):
            logout()
            st.rerun()

    st.markdown(
        """
        <div class="hero-banner">
            <div class="hero-pill">Profile &amp; Resume</div>
            <h1 class="hero-title">Candidate Profile &amp; Resume Upload</h1>
            <p class="hero-desc">
                Complete your profile details and upload your resume in PDF or DOCX format.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.form("profile_resume_form", clear_on_submit=False):
        left_col, right_col = st.columns(2, gap="large")

        with left_col:
            st.markdown("#### Candidate Information")
            full_name = st.text_input("Full Name", value=user.get("name", ""), placeholder="Enter your full name")
            email = st.text_input("Email Address", value=user.get("username", ""), placeholder="you@example.com")
            education = st.text_input("Education / Degree", placeholder="e.g., B.Tech in Computer Science")
            experience = st.selectbox(
                "Experience Level",
                ["Fresher / Student", "0–1 Years", "1–3 Years", "3+ Years"],
            )

        with right_col:
            st.markdown("#### Target Role & Resume")
            target_role = st.selectbox(
                "Target Job Role",
                [
                    "Python Developer",
                    "AI/ML Engineer",
                    "Data Analyst",
                    "Web Developer",
                    "Full Stack Developer",
                    "Software Engineer",
                ],
            )
            skills = st.text_input(
                "Technical Skills",
                placeholder="e.g., Python, SQL, Machine Learning, React",
            )
            uploaded_resume = st.file_uploader(
                "Upload Resume (PDF or DOCX)",
                type=["pdf", "docx"],
                help="Accepted formats: PDF, DOCX",
            )
            if uploaded_resume is not None:
                size_kb = round(uploaded_resume.size / 1024, 1)
                st.success(f"Selected: **{uploaded_resume.name}** ({size_kb} KB)")

        st.write("")
        submitted = st.form_submit_button("Save Profile & Resume", type="primary", use_container_width=True)

    if submitted:
        if not full_name.strip():
            st.error("Please enter your full name.")
        elif uploaded_resume is None:
            st.warning("Profile details saved! Please upload a PDF or DOCX resume to complete your setup.")
        else:
            st.success(
                f"Saved profile for **{full_name}** ({target_role}) with resume **{uploaded_resume.name}**."
            )
