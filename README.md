
# Research Assistant Agent with Tool Calling and RAG

An AI-powered research assistant that answers questions using uploaded research papers and web search. Built with Python, LangGraph, LangChain, Google Gemini, FAISS, Sentence Transformers, FastAPI, and Streamlit.

![Research Assistant Agent Workflow](screenshots/AI%20Research%20Assistant%20Workflow%20Dashboard.png)

## Project Overview

Research papers are often lengthy and difficult to navigate. This project aims to simplify research by allowing users to upload PDF or TXT documents, ask natural-language questions, retrieve relevant passages, and generate answers using an LLM.

The agent can use two tools:
- **Document Search:** Retrieves relevant passages from uploaded documents using semantic search.
- **Web Search:** Retrieves external information using Tavily.

Google Gemini generates the final response using the information returned by the selected tools.

## Core Features

- PDF and TXT document ingestion.
- Text extraction using PyMuPDF.
- Recursive text chunking with configurable chunk size and overlap.
- Local semantic embeddings using Sentence Transformers.
- Similarity search using FAISS.
- Retrieval-Augmented Generation (RAG).
- LangGraph-based agent orchestration.
- Tool calling for document retrieval and web search.
- Google Gemini integration for answer generation.
- FastAPI backend with document upload and research endpoints.
- Streamlit frontend for interactive usage.
- Automated testing using pytest.

## System Architecture

```mermaid
flowchart TD
    A[User] --> B[Streamlit Frontend]
    B --> C[FastAPI Backend]

    C --> D{Research Request}

    D --> E[LangGraph Agent]

    E --> F[Document Search Tool]
    E --> G[Web Search Tool]

    F --> H[Sentence Transformers]
    H --> I[FAISS Vector Store]

    I --> J[Relevant Document Passages]
    G --> K[Tavily Search Results]

    J --> L[Google Gemini]
    K --> L

    L --> M[Generated Research Answer]
    M --> C
    C --> B
```

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python 3.11 |
| Agent Orchestration | LangGraph |
| LLM Framework | LangChain |
| Language Model | Google Gemini |
| Embedding Model | Sentence Transformers |
| Embedding Model Used | all-MiniLM-L6-v2 |
| Vector Database | FAISS |
| Web Search | Tavily |
| PDF Extraction | PyMuPDF |
| Backend | FastAPI |
| Frontend | Streamlit |
| Testing | pytest |
| Version Control | Git and GitHub |

## Implementation Progress

| Phase | Component | Status |
|---|---|---|
| 1 | Project setup and environment configuration | Completed |
| 2 | PDF and TXT document ingestion | Completed |
| 3 | Text chunking and preprocessing | Completed |
| 4 | Sentence Transformer embeddings | Completed |
| 5 | FAISS vector store | Completed |
| 6 | RAG pipeline | Completed |
| 7 | Document search tool | Completed |
| 8 | Tavily web search tool | Completed |
| 9 | LangGraph agent and Gemini integration | Completed |
| 10 | FastAPI backend | Completed |
| 11 | Streamlit frontend | Completed |
| 12 | Unit and integration testing | Completed |
| 13 | Source-level citation improvements | Planned |
| 14 | Duplicate document detection | Planned |
| 15 | Retrieval and answer-quality evaluation | Planned |

## How It Works

### 1. Document Ingestion

Users can upload PDF or TXT files.

- PDF text is extracted using PyMuPDF.
- Each non-empty PDF page is represented as a document.
- TXT files are read with supported text encodings.
- Source filename and page metadata are preserved.

### 2. Text Chunking

Extracted text is split into smaller, overlapping chunks using LangChain's `RecursiveCharacterTextSplitter`.

Current configuration:

| Parameter | Value |
|---|---:|
| Chunk Size | 800 characters |
| Chunk Overlap | 150 characters |

Chunk metadata includes source information, page number, chunk index, and total chunks.

### 3. Embedding Generation

The `sentence-transformers/all-MiniLM-L6-v2` model converts text chunks into numerical embeddings.

| Property | Value |
|---|---|
| Model | all-MiniLM-L6-v2 |
| Embedding Dimension | 384 |
| Execution | Local CPU |
| Output Format | Normalized float32 vectors |

### 4. Vector Storage and Retrieval

FAISS stores the generated embeddings and performs similarity search.

The implementation uses `IndexFlatIP` with normalized embeddings, making inner-product similarity equivalent to cosine similarity.

Retrieved passages preserve their source and page metadata.

### 5. Agent and Tool Calling

The LangGraph agent has access to two tools:

**Document Search**
- Searches uploaded research documents.
- Retrieves semantically relevant passages.
- Returns source information and page numbers where available.

**Web Search**
- Uses Tavily to retrieve external information.
- Returns search results for the agent to use when answering.

Google Gemini processes the tool outputs and generates a structured response.

### 6. API and Frontend

The FastAPI backend exposes the following endpoints:

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Check backend status |
| POST | `/documents/upload` | Upload and index a document |
| POST | `/research/ask` | Submit a research question |

The Streamlit frontend provides:
- Backend connection status.
- PDF/TXT document upload.
- Document indexing information.
- Research question input.
- Generated answer display.

## Challenges Faced and Resolutions

| Challenge | Cause | Resolution |
|---|---|---|
| PDF extraction compatibility | Different PDF layouts and empty pages | Added page-wise extraction and empty-page handling |
| Embedding model setup | Local environment and model compatibility | Configured Sentence Transformers with CPU execution |
| Vector retrieval | Maintaining document source information | Preserved metadata throughout ingestion and retrieval |
| Tavily search parsing | Actual tool responses included strings, not only dictionaries | Updated result handling for dictionary, list, and string responses |
| Streamlit research request returning HTTP 500 | Backend agent tool execution raised an exception | Inspected backend traceback and corrected Tavily result parsing |
| API errors difficult to debug | Internal exceptions were hidden from API responses | Added server-side logging while keeping client error messages generic |
| Repeated document uploads | The same document could be indexed more than once | Identified content-hash-based duplicate detection as a required improvement |
| Answer traceability | Retrieved passages contain source metadata, but answer-level citations need stronger enforcement | Identified source-level citation validation as a future improvement |

## Testing

The project currently has **56 passing automated tests**.

| Test Module | Tests Passed |
|---|---:|
| Document Ingestion | 6 |
| Text Chunking | 7 |
| Embedding Generation | 9 |
| FAISS Vector Store | 9 |
| RAG Pipeline | 7 |
| Web Search Tool | 3 |
| Document Search Tool | 5 |
| Agent and Integration Tests | 6 |
| FastAPI | 4 |
| **Total** | **56** |

Run the complete test suite:

```powershell
pytest -v
```

## Live Integration Verification

The following components have also been tested with actual integrations:

| Component | Verification |
|---|---|
| Google Gemini | Successful API connection and answer generation |
| Tavily | Successful live web search |
| PDF Ingestion | Successfully extracted a 12-page research paper |
| Chunking | Generated 112 chunks from the research paper |
| FAISS | Successfully created and saved a vector index |
| Document Search | Retrieved relevant passages from the uploaded paper |
| LangGraph Agent | Successfully invoked document and web search tools |
| FastAPI | Successfully uploaded and indexed a document |
| Research API | Successfully generated a research answer |
| Streamlit | Successfully displayed the generated answer through the frontend |

## Example Research Paper

The system was tested using:

**IRGAN: A Minimax Game for Unifying Generative and Discriminative Information Retrieval Models**

| Property | Result |
|---|---|
| Pages Extracted | 12 |
| Chunks Generated | 112 |
| Embedding Model | all-MiniLM-L6-v2 |
| Vector Store | FAISS |
| Retrieval | Semantic similarity search |

Example research question:

> What problem does IRGAN aim to solve by combining generative and discriminative information retrieval models?

The system retrieved relevant passages from the uploaded research paper and used Gemini to generate an answer explaining the adversarial minimax framework, adaptive negative sampling, and the roles of the generator and discriminator.

## Screenshots

Add actual screenshots of the running application in the `screenshots/` directory.

### Streamlit Application

![Streamlit Application](screenshots/streamlit_dashboard_1.png)
### Document Upload and Indexing

![Document Indexing Confirmation](screenshots/document_upload.png)
![Document Upload](screenshots/document_upload_2.png)

### Research Question and Generated Answer

![Research Question and Generated Answer](screenshots/research_answer.png)

### FastAPI Swagger Documentation

![FastAPI Swagger Documentation](screenshots/fastapi_swagger.png)

## Project Structure

```text
research-assistant-agent/
│
├── app/
│   ├── agent/
│   │   └── graph.py
│   │
│   ├── rag/
│   │   ├── ingestion.py
│   │   ├── chunking.py
│   │   ├── embeddings.py
│   │   ├── vector_store.py
│   │   └── pipeline.py
│   │
│   ├── tools/
│   │   ├── web_search.py
│   │   └── document_search.py
│   │
│   ├── api/
│   │   ├── main.py
│   │   └── schemas.py
│   │
│   ├── frontend/
│   │   └── streamlit_app.py
│   │
│   └── core/
│
├── data/
│   ├── uploads/
│   ├── processed/
│   └── faiss_index/
│
├── tests/
│
├── scripts/
│
├── docs/
├── screenshots/
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```powershell
git clone https://github.com/BarnaliBhowmik/research-assistant-agent.git

cd research-assistant-agent
```

### 2. Create a Virtual Environment

```powershell
python -m venv .venv

.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```powershell
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root using `.env.example` as a reference.

Configure:

```env
GOOGLE_API_KEY=your_google_api_key
GOOGLE_MODEL=gemini-3.5-flash-lite
TAVILY_API_KEY=your_tavily_api_key
```

Do not commit your `.env` file or expose API keys.

## Running the Application

### Start the FastAPI Backend

Open the first terminal:

```powershell
uvicorn app.api.main:app --reload
```

Backend:

`http://127.0.0.1:8000`

Swagger documentation:

`http://127.0.0.1:8000/docs`

### Start the Streamlit Frontend

Open a second terminal and activate the virtual environment:

```powershell
.venv\Scripts\Activate.ps1

streamlit run app/frontend/streamlit_app.py
```

Frontend:

`http://localhost:8501`

## Current Limitations

- Duplicate document detection is not implemented yet.
- Answer-level source citation enforcement needs improvement.
- Retrieval and answer quality have not yet been evaluated using a formal benchmark.
- No dedicated mathematical computation tool is implemented.
- Conversation memory and persistent conversational context are not implemented.
- The current project has been tested locally and is not yet a production deployment.

## Future Improvements

- Implement content-hash-based duplicate document detection.
- Improve source-level citations and evidence traceability.
- Add retrieval evaluation using Recall@K, Precision@K, and MRR.
- Evaluate answer quality and faithfulness against source documents.
- Add conversation memory.
- Add a mathematical computation tool.
- Improve agent routing between document search and web search.
- Add deployment and monitoring support.

## Project Status

The core research assistant workflow is implemented and working locally.

Users can upload research documents, retrieve relevant passages, ask research questions, and receive LLM-generated answers through a Streamlit interface.

The project is currently undergoing further improvements in retrieval quality, citation reliability, and evaluation.