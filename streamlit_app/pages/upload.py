"""Document upload page."""

import httpx
import streamlit as st

st.set_page_config(page_title="Upload - AI Compliance Assistant", layout="wide")

if not st.session_state.get("auth_token"):
    st.warning("Please login first.")
    st.stop()

st.title("Upload Policy Documents")
st.markdown("Upload policy documents to be indexed and searchable by the assistant.")

with st.form("upload_form"):
    uploaded_file = st.file_uploader(
        "Choose a file",
        type=["pdf", "docx", "txt", "md", "csv", "json"],
        help="Supported formats: PDF, DOCX, TXT, Markdown, CSV, JSON",
    )

    col1, col2 = st.columns(2)
    with col1:
        title = st.text_input("Document Title (optional)")
        department = st.text_input("Department (optional)")
        policy_category = st.text_input("Policy Category (optional)")
    with col2:
        description = st.text_area("Description (optional)", height=100)
        policy_owner = st.text_input("Policy Owner (optional)")
        version = st.text_input("Version (optional)")

    submitted = st.form_submit_button("Upload Document")

    if submitted and uploaded_file:
        with st.spinner("Uploading document..."):
            try:
                files = {"file": (uploaded_file.name, uploaded_file.getvalue())}
                data = {}
                if title:
                    data["title"] = title
                if description:
                    data["description"] = description
                if department:
                    data["department"] = department
                if policy_owner:
                    data["policy_owner"] = policy_owner
                if policy_category:
                    data["policy_category"] = policy_category
                if version:
                    data["version"] = version

                response = httpx.post(
                    "http://localhost:8000/api/v1/documents/upload",
                    files=files,
                    data=data,
                    headers={
                        "Authorization": f"Bearer {st.session_state.auth_token}"
                    },
                    timeout=30,
                )

                if response.status_code == 201:
                    doc = response.json()
                    st.success(
                        f"Document '{doc['original_filename']}' uploaded successfully! "
                        f"(ID: {doc['id']})"
                    )
                else:
                    error = response.json().get("error", {}).get("message", "Upload failed")
                    st.error(error)

            except httpx.ConnectError:
                st.error("Cannot connect to backend. Is the server running?")
    elif submitted:
        st.warning("Please select a file to upload.")
