"""Unauthenticated login view for InterviewIQ V1."""

import streamlit as st

from frontend.components.auth_forms import render_login_form


def render_login_view() -> None:
    """Render the centered login screen."""
    st.write("")
    st.write("")
    _, center_col, _ = st.columns([1.15, 1.3, 1.15])

    with center_col:
        st.markdown(
            """
            <div class="login-brand">
                <div class="brand-badge">IQ</div>
                <h1 class="brand-title">InterviewIQ</h1>
                <p class="brand-subtitle">AI-Based Interview Preparation &amp; Evaluation</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        render_login_form()
