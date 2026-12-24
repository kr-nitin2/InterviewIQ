"""Authentication form components for InterviewIQ."""

import streamlit as st

from frontend.state.session import login


def render_login_form() -> None:
    """Render the login card and handle submission."""
    with st.container(border=True):
        st.markdown("#### Sign in to your account")
        st.caption("Enter your credentials to access InterviewIQ.")

        with st.form("login_form", clear_on_submit=False, border=False):
            identifier = st.text_input(
                "Email or Username",
                placeholder="candidate@interviewiq.ai",
            )
            password = st.text_input(
                "Password",
                type="password",
                placeholder="Enter your password",
            )
            st.write("")
            submitted = st.form_submit_button("Sign In", use_container_width=True, type="primary")

        if submitted:
            success, error_message = login(identifier, password)
            if success:
                st.rerun()
            else:
                st.error(error_message)
