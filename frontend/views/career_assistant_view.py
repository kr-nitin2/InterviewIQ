"""AI Career Assistant view (UI only) for InterviewIQ."""

import streamlit as st

from frontend.state.session import logout, set_active_page


def render_career_assistant_view() -> None:
    """Render the AI Career Assistant chat UI."""
    nav_col, _, logout_col = st.columns([1.6, 3.4, 1])
    with nav_col:
        if st.button("← Back to Dashboard", key="assistant_back_btn", use_container_width=True):
            set_active_page("dashboard")
            st.rerun()
    with logout_col:
        if st.button("Logout", key="assistant_logout_btn", use_container_width=True):
            logout()
            st.rerun()

    st.markdown(
        """
        <div class="hero-banner">
            <div class="hero-pill">AI Career Assistant</div>
            <h1 class="hero-title">AI Career Assistant</h1>
            <p class="hero-desc">
                Get guidance on career paths, resume improvements, interview strategy, and skill roadmaps.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if "assistant_messages" not in st.session_state:
        st.session_state["assistant_messages"] = [
            {
                "role": "assistant",
                "content": (
                    "Hello! I am your **InterviewIQ Career Assistant**. "
                    "Ask me about target job roles, resume tips, or interview preparation strategies."
                ),
            }
        ]

    with st.container(border=True):
        for msg in st.session_state["assistant_messages"]:
            with st.chat_message(msg["role"]):
                st.markdown(msg["content"])

        prompt = st.chat_input("Ask anything about your career or interview prep...")
        if prompt:
            st.session_state["assistant_messages"].append({"role": "user", "content": prompt})
            st.session_state["assistant_messages"].append(
                {
                    "role": "assistant",
                    "content": (
                        f"Thanks for asking about **\"{prompt}\"**! "
                        "Focus on structuring your core concepts, projects, and STAR examples clearly."
                    ),
                }
            )
            st.rerun()
