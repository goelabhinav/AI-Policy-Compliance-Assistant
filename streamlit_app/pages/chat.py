"""Chat page for the AI Policy & Compliance Assistant."""

import httpx
import streamlit as st

st.set_page_config(page_title="Chat - AI Compliance Assistant", layout="wide")

if not st.session_state.get("auth_token"):
    st.warning("Please login first.")
    st.stop()

# Session state for chat
if "messages" not in st.session_state:
    st.session_state.messages = []
if "chat_session_id" not in st.session_state:
    st.session_state.chat_session_id = None

st.title("Compliance Chat Assistant")
st.markdown("Ask questions about policies, compliance requirements, and governance standards.")

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

        # Show citations for assistant messages
        if msg["role"] == "assistant" and msg.get("citations"):
            with st.expander("View Sources"):
                for citation in msg["citations"]:
                    source = citation.get("source_file", "Unknown")
                    section = citation.get("section", "")
                    score = citation.get("score", 0)
                    st.markdown(
                        f"**[Source {citation['index']}]** {source}"
                        + (f" | Section: {section}" if section else "")
                        + f" | Relevance: {score:.2f}"
                    )

        # Show metrics for assistant messages
        if msg["role"] == "assistant" and msg.get("metrics"):
            with st.expander("Performance Metrics"):
                metrics = msg["metrics"]
                cols = st.columns(4)
                cols[0].metric("Retrieval", f"{metrics.get('retrieval_latency_ms', 0):.0f}ms")
                cols[1].metric("Generation", f"{metrics.get('generation_latency_ms', 0):.0f}ms")
                cols[2].metric("Total", f"{metrics.get('total_latency_ms', 0):.0f}ms")
                cols[3].metric("Tokens", metrics.get("tokens_completion", 0))

# Chat input
if prompt := st.chat_input("Ask a compliance question..."):
    # Add user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Get assistant response
    with st.chat_message("assistant"):
        with st.spinner("Searching policies and generating response..."):
            try:
                response = httpx.post(
                    "http://localhost:8000/api/v1/assistant/ask",
                    json={
                        "question": prompt,
                        "session_id": st.session_state.chat_session_id,
                    },
                    headers={
                        "Authorization": f"Bearer {st.session_state.auth_token}"
                    },
                    timeout=60,
                )

                if response.status_code == 200:
                    data = response.json()
                    answer = data["answer"]
                    citations = data.get("citations", [])
                    metrics = data.get("metrics", {})
                    st.session_state.chat_session_id = data.get("session_id")

                    st.markdown(answer)

                    if citations:
                        with st.expander("View Sources"):
                            for citation in citations:
                                source = citation.get("source_file", "Unknown")
                                section = citation.get("section", "")
                                score = citation.get("score", 0)
                                st.markdown(
                                    f"**[Source {citation['index']}]** {source}"
                                    + (f" | Section: {section}" if section else "")
                                    + f" | Relevance: {score:.2f}"
                                )

                    if metrics:
                        with st.expander("Performance Metrics"):
                            cols = st.columns(4)
                            cols[0].metric(
                                "Retrieval", f"{metrics.get('retrieval_latency_ms', 0):.0f}ms"
                            )
                            cols[1].metric(
                                "Generation",
                                f"{metrics.get('generation_latency_ms', 0):.0f}ms",
                            )
                            cols[2].metric(
                                "Total", f"{metrics.get('total_latency_ms', 0):.0f}ms"
                            )
                            cols[3].metric("Tokens", metrics.get("tokens_completion", 0))

                    st.session_state.messages.append(
                        {
                            "role": "assistant",
                            "content": answer,
                            "citations": citations,
                            "metrics": metrics,
                        }
                    )
                else:
                    error_msg = response.json().get("error", {}).get("message", "Request failed")
                    st.error(error_msg)

            except httpx.ConnectError:
                st.error("Cannot connect to backend. Is the server running?")
            except httpx.ReadTimeout:
                st.error("Request timed out. The query may be too complex.")

# Sidebar: session management
with st.sidebar:
    st.markdown("### Chat Sessions")
    if st.button("New Chat"):
        st.session_state.messages = []
        st.session_state.chat_session_id = None
        st.rerun()
