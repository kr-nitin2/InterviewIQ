"""Session state and V1 mock authentication helpers."""

from __future__ import annotations

import streamlit as st

# Mock users for frontend session flow
MOCK_USERS: dict[str, dict[str, str]] = {
    "candidate@interviewiq.ai": {
        "password": "password123",
        "name": "Candidate",
        "role": "Candidate",
    },
    "admin": {
        "password": "password123",
        "name": "Administrator",
        "role": "Admin",
    },
}


def init_session_state() -> None:
    """Initialize authentication and navigation keys, restoring from query_params on reload."""
    if "is_authenticated" not in st.session_state:
        qp_user = st.query_params.get("user", "")
        user_record = MOCK_USERS.get(qp_user) if qp_user else None
        if user_record:
            st.session_state["is_authenticated"] = True
            st.session_state["current_user"] = {
                "username": qp_user,
                "name": user_record["name"],
                "role": user_record["role"],
            }
            qp_page = st.query_params.get("page", "dashboard")
            allowed_pages = {
                "dashboard",
                "profile_resume",
                "career_assistant",
                "mock_interview",
                "reports",
            }
            st.session_state["active_page"] = (
                qp_page if qp_page in allowed_pages else "dashboard"
            )
            return

        st.session_state["is_authenticated"] = False

    if "current_user" not in st.session_state:
        st.session_state["current_user"] = None
    if "active_page" not in st.session_state:
        st.session_state["active_page"] = "dashboard"


def get_active_page() -> str:
    """Return the current active page key."""
    return str(st.session_state.get("active_page", "dashboard"))


def set_active_page(page: str) -> None:
    """Set the current active page key and persist in query_params."""
    st.session_state["active_page"] = page
    st.query_params["page"] = page


def is_authenticated() -> bool:
    """Return True if a user is currently logged in."""
    return bool(st.session_state.get("is_authenticated", False))


def get_current_user() -> dict[str, str] | None:
    """Return the currently logged-in user dictionary, or None."""
    return st.session_state.get("current_user")


def login(identifier: str, password: str) -> tuple[bool, str]:
    """Validate credentials against mock users and persist session state."""
    cleaned_id = identifier.strip().lower()
    if not cleaned_id or not password:
        return False, "Please enter both your email/username and password."

    user_record = MOCK_USERS.get(cleaned_id)
    if not user_record or user_record["password"] != password:
        return False, "Invalid email/username or password."

    st.session_state["is_authenticated"] = True
    st.session_state["current_user"] = {
        "username": cleaned_id,
        "name": user_record["name"],
        "role": user_record["role"],
    }
    st.session_state["active_page"] = "dashboard"
    st.query_params["user"] = cleaned_id
    st.query_params["page"] = "dashboard"
    return True, ""


def logout() -> None:
    """Clear authentication state and query params to log the user out."""
    st.session_state["is_authenticated"] = False
    st.session_state["current_user"] = None
    st.session_state["active_page"] = "dashboard"
    st.query_params.clear()
