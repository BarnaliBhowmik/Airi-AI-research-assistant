from pathlib import Path

import requests
import streamlit as st


# ---------------------------------------------------------
# Configuration
# ---------------------------------------------------------

API_URL = "http://127.0.0.1:8000"
PROJECT_ROOT = Path(__file__).resolve().parents[2]
MASCOT_PATH = PROJECT_ROOT / "assets" / "airi_mascot.png"

st.set_page_config(
    page_title="Research Assistant | Airi",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ---------------------------------------------------------
# Session state
# ---------------------------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "upload_result" not in st.session_state:
    st.session_state.upload_result = None

if "last_uploaded_file" not in st.session_state:
    st.session_state.last_uploaded_file = None



# ---------------------------------------------------------
# Custom styling
# ---------------------------------------------------------

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap');

    .stApp {
        background: #f5f7fc;
        color: #17243b;
    }

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
        color: #17243b;
    }

    [data-testid="stHeader"] {
        background: #f5f7fc;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background: #101a32;
    }

    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3,
    [data-testid="stSidebar"] span,
    [data-testid="stSidebar"] small {
        color: #edf3ff !important;
    }

    [data-testid="stSidebar"] input {
        color: #17243b !important;
        background: #ffffff !important;
    }

    [data-testid="stSidebar"] [data-testid="stFileUploader"] {
        background: #1a2744;
        border-radius: 12px;
        padding: 10px;
    }

    /* Hero */
    .hero-card {
        background: linear-gradient(120deg, #142342, #203e70);
        border-radius: 20px;
        padding: 28px 30px;
        margin-bottom: 20px;
        box-shadow: 0 8px 24px rgba(21, 39, 75, 0.12);
    }

    .hero-eyebrow {
        color: #c5dcff !important;
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 2px;
        text-transform: uppercase;
    }

    .hero-title {
        color: #ffffff !important;
        font-family: 'Manrope', sans-serif;
        font-size: 30px;
        font-weight: 800;
        line-height: 1.3;
        margin: 10px 0;
    }

    .hero-description {
        color: #e3edff !important;
        font-size: 14px;
        line-height: 1.6;
    }

    /* Headings and descriptions */
    .section-heading {
        color: #172b4d !important;
        font-family: 'Manrope', sans-serif;
        font-size: 21px;
        font-weight: 800;
    }

    .section-subtitle {
        color: #52627c !important;
        font-size: 13px;
    }

    /* Mascot */
    .mascot-card {
        background: #ffffff;
        border: 1px solid #dce4f0;
        border-radius: 18px;
        padding: 18px;
        text-align: center;
        box-shadow: 0 5px 18px rgba(26, 48, 86, 0.05);
    }

    .mascot-name {
        color: #172b4d !important;
        font-family: 'Manrope', sans-serif;
        font-size: 18px;
        font-weight: 800;
    }

    .mascot-message {
        color: #52627c !important;
        font-size: 12px;
        line-height: 1.5;
    }

    .mascot-fallback {
        font-size: 62px;
    }

    /* Welcome card */
    .info-card {
        background: #ffffff;
        border: 1px solid #dce4f0;
        border-radius: 14px;
        padding: 15px 17px;
        margin: 8px 0 15px 0;
    }

    .info-card-title {
        color: #172b4d !important;
        font-weight: 700;
        font-size: 14px;
    }

    .info-card-text {
        color: #52627c !important;
        font-size: 13px;
        line-height: 1.6;
    }

    /* Buttons */
    div.stButton > button {
        color: #203657 !important;
        background: #ffffff;
        border-radius: 10px;
        font-weight: 600;
        border: 1px solid #d3deed;
    }

    div.stButton > button[kind="primary"] {
        color: #ffffff !important;
        background: #315fbd;
        border: none;
    }

    /* Chat */
    [data-testid="stChatMessage"] {
        background: #ffffff;
        color: #17243b !important;
        border: 1px solid #dce4f0;
        border-radius: 14px;
        padding: 12px 16px;
        margin-bottom: 12px;
    }

    [data-testid="stChatMessage"] p,
    [data-testid="stChatMessage"] li,
    [data-testid="stChatMessage"] h1,
    [data-testid="stChatMessage"] h2,
    [data-testid="stChatMessage"] h3,
    [data-testid="stChatMessage"] strong {
        color: #17243b !important;
    }

    [data-testid="stChatInput"] textarea {
        color: #17243b !important;
        background: #ffffff !important;
    }

    [data-testid="stChatInput"] textarea::placeholder {
        color: #66758e !important;
    }

    /* Metrics */
    [data-testid="stMetric"] {
        background: #ffffff;
        border: 1px solid #dce4f0;
        border-radius: 12px;
        padding: 12px;
    }

    [data-testid="stMetricLabel"],
    [data-testid="stMetricValue"] {
        color: #17243b !important;
    }

    /* General text */
    .stMarkdown p,
    .stMarkdown li,
    .stMarkdown label {
        color: #263751;
    }

    .footer-text {
        color: #687891 !important;
        font-size: 11px;
        text-align: center;
        padding: 22px 0 8px 0;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------------
# API helpers
# ---------------------------------------------------------

def check_backend():
    try:
        response = requests.get(
            f"{API_URL}/health",
            timeout=5,
        )
        return response.status_code == 200
    except requests.RequestException:
        return False


def upload_document(uploaded_file):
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
            return response.json(), None

        return None, response.text

    except requests.RequestException as error:
        return None, str(error)


def ask_research_question(question):
    try:
        response = requests.post(
            f"{API_URL}/research/ask",
            json={"question": question.strip()},
            timeout=300,
        )

        if response.status_code == 200:
            return response.json().get("answer", "The API returned an empty answer."), None

        return None, response.text

    except requests.RequestException as error:
        return None, str(error)


def submit_question(question):
    question = question.strip()

    if not question:
        return

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question,
        }
    )

    with st.spinner("Airi is reviewing the research evidence..."):
        answer, error = ask_research_question(question)

    if error:
        assistant_response = (
            "I couldn't complete that research request. "
            "Please check the backend connection and try again.\n\n"
            f"Technical detail: {error}"
        )
    else:
        assistant_response = answer

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": assistant_response,
        }
    )


# ---------------------------------------------------------
# Backend status
# ---------------------------------------------------------

backend_online = check_backend()


# ---------------------------------------------------------
# Sidebar: document library
# ---------------------------------------------------------

with st.sidebar:
    st.markdown("## 📚 Research Workspace")
    st.caption("Your document library")

    if backend_online:
        st.success("Backend connected")
    else:
        st.error("Backend offline")
        st.caption("Start FastAPI in a separate terminal.")

    st.divider()

    st.markdown("### Add a research document")

    uploaded_file = st.file_uploader(
        "Choose a PDF or TXT file",
        type=["pdf", "txt"],
        help="Upload a research paper or text document for semantic search.",
    )

    if uploaded_file is not None:
        st.caption(f"Selected: **{uploaded_file.name}**")

        if st.button(
            "Upload and index",
            type="primary",
            use_container_width=True,
            disabled=not backend_online,
        ):
            with st.spinner("Reading and indexing your document..."):
                result, error = upload_document(uploaded_file)

            if error:
                st.error(f"Upload failed: {error}")
            else:
                st.session_state.upload_result = result
                st.session_state.last_uploaded_file = uploaded_file.name
                st.success("Document indexed successfully.")

    if st.session_state.upload_result:
        result = st.session_state.upload_result

        st.divider()
        st.markdown("### Latest indexing result")

        st.metric("Pages extracted", result.get("pages_loaded", 0))
        st.metric("Chunks created", result.get("chunks_created", 0))
        st.metric("Total indexed chunks", result.get("total_indexed_chunks", 0))

        st.caption(
            f"Latest document: {st.session_state.last_uploaded_file}"
        )

    st.divider()

    st.markdown("### How to use")
    st.markdown(
        """
        1. Upload a research paper.
        2. Wait for indexing to finish.
        3. Ask a question in the chat.
        4. Review the generated answer.
        """
    )

    st.warning(
        "Until duplicate-upload protection is implemented, "
        "avoid uploading the same document more than once."
    )

    st.divider()

    if st.button("Clear conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()


# ---------------------------------------------------------
# Main header
# ---------------------------------------------------------

header_col, mascot_col = st.columns([3.2, 1.1], vertical_alignment="center")

with header_col:
    st.markdown(
        """
        <div class="hero-card">
            <div class="hero-eyebrow">AI-powered research workspace</div>
            <div class="hero-title">Research smarter.<br>Understand deeper.</div>
            <p class="hero-description">
                Upload research papers, explore their contents, and ask
                questions using document retrieval and an AI research agent.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

with mascot_col:
    st.markdown('<div class="mascot-card">', unsafe_allow_html=True)

    if MASCOT_PATH.exists():
        st.image(str(MASCOT_PATH), use_container_width=True)
    else:
        st.markdown(
            '<div class="mascot-fallback">👩🏻‍💻</div>',
            unsafe_allow_html=True,
        )

    st.markdown(
        """
        <div class="mascot-name">Airi</div>
        <div class="mascot-message">
            Your research companion<br>
            Calm · Curious · Focused
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown("</div>", unsafe_allow_html=True)


# ---------------------------------------------------------
# Workspace status
# ---------------------------------------------------------

st.markdown(
    '<div class="section-heading">Your research assistant</div>',
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="section-subtitle">'
    'Ask questions about your indexed documents or explore a research topic.'
    '</div>',
    unsafe_allow_html=True,
)

status_col1, status_col2, status_col3 = st.columns(3)

with status_col1:
    st.metric(
        "Backend",
        "Online" if backend_online else "Offline",
    )

with status_col2:
    st.metric(
        "Document indexed",
        "Yes" if st.session_state.upload_result else "Not yet",
    )

with status_col3:
    st.metric(
        "Conversation messages",
        len(st.session_state.messages),
    )


# ---------------------------------------------------------
# Suggested questions
# ---------------------------------------------------------

st.markdown("#### Try asking")

suggestions = [
    "What is the main problem addressed in this paper?",
    "Explain the proposed methodology.",
    "What are the key findings and limitations?",
]

suggestion_columns = st.columns(3)

for index, suggestion in enumerate(suggestions):
    with suggestion_columns[index]:
        if st.button(
            suggestion,
            key=f"suggestion_{index}",
            use_container_width=True,
            disabled=not backend_online,
        ):
            submit_question(suggestion)
            st.rerun()


# ---------------------------------------------------------
# Chat interface
# ---------------------------------------------------------

st.divider()
st.markdown("#### Research conversation")

if not st.session_state.messages:
    st.markdown(
        """
        <div class="info-card">
            <div class="info-card-title">👋 Hello! I'm Airi.</div>
            <div class="info-card-text">
                I can help you understand research papers, locate relevant
                passages, explain technical concepts, and explore research
                questions. Upload a document from the sidebar and ask me
                anything about it.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

for message in st.session_state.messages:
    avatar = "🧑‍💻" if message["role"] == "user" else "👩🏻‍💻"

    with st.chat_message(message["role"], avatar=avatar):
        st.markdown(message["content"])


question = st.chat_input(
    "Ask Airi a research question...",
    disabled=not backend_online,
)

if question:
    submit_question(question)
    st.rerun()


# ---------------------------------------------------------
# Footer
# ---------------------------------------------------------

st.markdown(
    """
    <div class="footer-text">
        Built with LangGraph · Gemini · Sentence Transformers · FAISS
        · FastAPI · Streamlit
    </div>
    """,
    unsafe_allow_html=True,
)