
import requests
import streamlit as st

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="Research Assistant Agent",
    page_icon="📚",
    layout="wide",
)

st.title("📚 Research Assistant Agent")
st.caption("Research papers made easier with RAG and Gemini.")

# Check backend status
try:
    health_response = requests.get(
        f"{API_URL}/health",
        timeout=5,
    )
    backend_online = health_response.status_code == 200
except requests.RequestException:
    backend_online = False

if backend_online:
    st.success("Backend connected")
else:
    st.error("Backend is offline. Start the FastAPI server first.")

st.divider()

# Document upload
st.header("1. Upload Research Documents")

uploaded_file = st.file_uploader(
    "Upload a PDF or TXT file",
    type=["pdf", "txt"],
)

if uploaded_file is not None:
    if st.button("Upload and Index Document", disabled=not backend_online):
        with st.spinner("Extracting, chunking, and indexing document..."):
            try:
                response = requests.post(
                    f"{API_URL}/documents/upload",
                    files={
                        "file": (
                            uploaded_file.name,
                            uploaded_file.getvalue(),
                            uploaded_file.type or "application/octet-stream",
                        )
                    },
                    timeout=300,
                )

                if response.status_code == 200:
                    result = response.json()

                    st.success(result["message"])

                    col1, col2, col3 = st.columns(3)

                    col1.metric("Pages loaded", result["pages_loaded"])
                    col2.metric("Chunks created", result["chunks_created"])
                    col3.metric("Total indexed chunks", result["total_indexed_chunks"])

                else:
                    st.error(f"Upload failed: {response.text}")

            except requests.RequestException as error:
                st.error(f"Could not connect to the API: {error}")

st.divider()

# Research question
st.header("2. Ask a Research Question")

question = st.text_area(
    "Enter your question",
    placeholder="Example: What problem does IRGAN aim to solve?",
    height=100,
)

if st.button("Generate Research Answer", disabled=not backend_online):
    if not question.strip():
        st.warning("Please enter a research question.")
    else:
        with st.spinner("Researching your question..."):
            try:
                response = requests.post(
                    f"{API_URL}/research/ask",
                    json={"question": question.strip()},
                    timeout=300,
                )

                if response.status_code == 200:
                    result = response.json()

                    st.subheader("Research Answer")
                    st.markdown(result["answer"])

                else:
                    st.error(f"Research request failed: {response.text}")

            except requests.RequestException as error:
                st.error(f"Could not connect to the API: {error}")

st.divider()

st.caption(
    "Built with LangGraph, Gemini, Sentence Transformers, FAISS, "
    "FastAPI, and Streamlit."
)
