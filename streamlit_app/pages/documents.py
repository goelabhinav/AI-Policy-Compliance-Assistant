"""Document library page."""

import httpx
import streamlit as st

st.set_page_config(page_title="Documents - AI Compliance Assistant", layout="wide")

if not st.session_state.get("auth_token"):
    st.warning("Please login first.")
    st.stop()

st.title("Document Library")
st.markdown("View and manage uploaded policy documents.")


def _fetch_documents() -> dict | None:
    try:
        response = httpx.get(
            "http://localhost:8000/api/v1/documents/",
            headers={"Authorization": f"Bearer {st.session_state.auth_token}"},
            timeout=10,
        )
        if response.status_code == 200:
            return response.json()
        return None
    except httpx.ConnectError:
        st.error("Cannot connect to backend.")
        return None


def _delete_document(doc_id: str) -> bool:
    try:
        response = httpx.delete(
            f"http://localhost:8000/api/v1/documents/{doc_id}",
            headers={"Authorization": f"Bearer {st.session_state.auth_token}"},
            timeout=10,
        )
        return response.status_code == 200
    except httpx.ConnectError:
        return False


# Fetch and display documents
data = _fetch_documents()

if data and data.get("documents"):
    documents = data["documents"]
    st.markdown(f"**{data['total']} documents** in the library")

    for doc in documents:
        with st.container():
            col1, col2, col3, col4 = st.columns([3, 1, 1, 1])

            with col1:
                st.markdown(f"**{doc['original_filename']}**")
                if doc.get("title"):
                    st.caption(doc["title"])

            with col2:
                status = doc["status"]
                status_colors = {
                    "uploaded": "blue",
                    "ingesting": "orange",
                    "indexed": "green",
                    "failed": "red",
                }
                color = status_colors.get(status, "gray")
                st.markdown(f":{color}[{status.upper()}]")

            with col3:
                size_kb = doc["file_size"] / 1024
                if size_kb > 1024:
                    st.caption(f"{size_kb / 1024:.1f} MB")
                else:
                    st.caption(f"{size_kb:.1f} KB")

            with col4:
                if st.button("Delete", key=f"del_{doc['id']}"):
                    if _delete_document(doc["id"]):
                        st.success("Deleted")
                        st.rerun()
                    else:
                        st.error("Failed to delete")

            st.divider()
else:
    st.info("No documents uploaded yet. Go to the Upload page to add policy documents.")
