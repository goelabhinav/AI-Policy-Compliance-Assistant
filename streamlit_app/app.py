"""Streamlit MVP frontend for the AI Policy & Compliance Assistant."""

import streamlit as st

st.set_page_config(
    page_title="AI Policy & Compliance Assistant",
    page_icon="shield",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Session state initialization
if "auth_token" not in st.session_state:
    st.session_state.auth_token = None
if "user" not in st.session_state:
    st.session_state.user = None


def main() -> None:
    st.sidebar.title("AI Compliance Assistant")

    if st.session_state.auth_token:
        st.sidebar.success(f"Logged in as {st.session_state.user['full_name']}")
        if st.sidebar.button("Logout"):
            st.session_state.auth_token = None
            st.session_state.user = None
            st.rerun()

        st.sidebar.markdown("---")
        st.sidebar.markdown("### Navigation")
        st.sidebar.page_link("pages/chat.py", label="Chat Assistant")
        st.sidebar.page_link("pages/upload.py", label="Upload Documents")
        st.sidebar.page_link("pages/documents.py", label="Document Library")
    else:
        _show_login_page()


def _show_login_page() -> None:
    """Show login/register form."""
    st.title("AI Policy & Compliance Assistant")
    st.markdown("Enterprise governance, compliance validation, and policy retrieval powered by AI.")

    tab_login, tab_register = st.tabs(["Login", "Register"])

    with tab_login:
        with st.form("login_form"):
            email = st.text_input("Email")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Login")

            if submitted and email and password:
                _login(email, password)

    with tab_register:
        with st.form("register_form"):
            reg_name = st.text_input("Full Name")
            reg_email = st.text_input("Email")
            reg_password = st.text_input("Password", type="password")
            reg_submitted = st.form_submit_button("Register")

            if reg_submitted and reg_name and reg_email and reg_password:
                _register(reg_name, reg_email, reg_password)


def _login(email: str, password: str) -> None:
    import httpx

    try:
        response = httpx.post(
            "http://localhost:8000/api/v1/auth/login",
            json={"email": email, "password": password},
            timeout=10,
        )
        if response.status_code == 200:
            data = response.json()
            st.session_state.auth_token = data["access_token"]

            # Fetch user info
            user_response = httpx.get(
                "http://localhost:8000/api/v1/auth/me",
                headers={"Authorization": f"Bearer {data['access_token']}"},
                timeout=10,
            )
            if user_response.status_code == 200:
                st.session_state.user = user_response.json()
            st.rerun()
        else:
            st.error(response.json().get("error", {}).get("message", "Login failed"))
    except httpx.ConnectError:
        st.error("Cannot connect to backend. Is the server running?")


def _register(name: str, email: str, password: str) -> None:
    import httpx

    try:
        response = httpx.post(
            "http://localhost:8000/api/v1/auth/register",
            json={"full_name": name, "email": email, "password": password},
            timeout=10,
        )
        if response.status_code == 201:
            st.success("Registration successful! Please login.")
        else:
            st.error(response.json().get("error", {}).get("message", "Registration failed"))
    except httpx.ConnectError:
        st.error("Cannot connect to backend. Is the server running?")


if __name__ == "__main__":
    main()
