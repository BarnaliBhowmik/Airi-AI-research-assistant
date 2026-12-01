
# Research Assistant Agent with Tool Calling and RAG

![Research Assistant Agent Workflow](screenshots/AI%20Research%20Assistant%20Workflow%20Dashboard.png)

An AI-powered research assistant built using Python, LangGraph, LangChain, Gemini, FAISS, and Sentence Transformers.

## Project Objective

The objective is to build an intelligent research assistant that can understand research queries, retrieve information from uploaded documents and the web, use external tools, and generate structured, evidence-backed responses.

### Core Capabilities

- PDF and TXT document ingestion
- Semantic document retrieval using FAISS
- LLM-powered research planning
- Tool calling and execution
- Web search using Tavily
- Mathematical calculations
- Multi-step research workflows
- Evidence-backed responses with source references
- Conversation state and memory
- FastAPI backend
- Streamlit frontend

## Architecture

### Planned Workflow

```mermaid
flowchart TD
    A[User Research Query] --> B[LangGraph Agent]
    C[PDF / TXT Documents] --> D[Document Ingestion]
    D --> E[Text Chunking]
    E --> F[Sentence Transformer Embeddings]
    F --> G[FAISS Vector Store]

    B --> H{Tool Selection}
    H --> I[Document Search]
    H --> J[Web Search - Tavily]
    H --> K[Math Tool]

    G --> I
    I --> L[Retrieved Evidence]
    J --> L
    K --> M[Calculation Results]

    L --> N[Gemini LLM]
    M --> N
    N --> O[Evidence-Backed Response]
```

*Agent orchestration and remaining application layers are under development.*

## Technology Stack

| Component | Technology |
|---|---|
| Language | Python 3.11 |
| Agent Orchestration | LangGraph |
| LLM Framework | LangChain |
| Language Model | Google Gemini |
| Embeddings | Sentence Transformers |
| Vector Store | FAISS |
| Web Search | Tavily |
| PDF Processing | PyMuPDF |
| Backend | FastAPI |
| Frontend | Streamlit |
| Testing | Pytest |

## Implementation Phases

| Phase | Description | Status |
|---|---|---|
| 1 | Environment setup and project structure | Completed |
| 2 | Document ingestion and preprocessing | Completed |
| 3 | Text chunking and embedding generation | Completed |
| 4 | FAISS vector storage and RAG pipeline | Completed |
| 5 | Web search and document search tools | Completed |
| 6 | LangGraph agent and Gemini tool calling | Pending |
| 7 | Mathematical tool and multi-step workflows | Pending |
| 8 | FastAPI backend | Pending |
| 9 | Streamlit frontend | Pending |
| 10 | Conversation memory and context | Pending |
| 11 | End-to-end evaluation and documentation | Pending |

## Current Development Progress

### Implemented Components

- **Document Ingestion:** PDF and TXT loading with metadata extraction.
- **Text Chunking:** Recursive text splitting with configurable chunk size and overlap.
- **Embedding Generation:** Sentence Transformers using `all-MiniLM-L6-v2` (384-dimensional embeddings).
- **Vector Store:** FAISS similarity search using normalized embeddings.
- **RAG Pipeline:** Integrated ingestion, chunking, embeddings, indexing, and retrieval.
- **Web Search Tool:** Tavily-powered web search.
- **Document Search Tool:** Retrieves relevant passages from indexed documents.

### Test Results

**46 unit tests passed** across the implemented components.

| Component | Tests Passed | Testing Purpose |
|---|---:|---|
| Document Ingestion | 6 | PDF/TXT loading, metadata and validation |
| Text Chunking | 7 | Chunk size, overlap and metadata preservation |
| Embeddings | 9 | Embedding generation and vector validation |
| FAISS Vector Store | 9 | Indexing, similarity search and persistence |
| RAG Pipeline | 7 | End-to-end RAG component integration |
| Web Search Tool | 3 | Search result formatting and input validation |
| Document Search Tool | 5 | Passage retrieval and error handling |
| **Total** | **46** | **All current unit tests passing** |

**Testing notes:**
- External dependencies are mocked where appropriate in unit tests.
- Controlled embeddings are used in selected tests for reproducibility.
- These results demonstrate component-level correctness, not LLM answer accuracy or production performance.
- Real API and end-to-end evaluation will be performed after agent integration.

## Planned Evaluation

| Evaluation Area | Metrics |
|---|---|
| Retrieval Quality | Precision@K, Recall@K, MRR |
| Answer Quality | Faithfulness, relevance, evidence support |
| Agent Performance | Tool selection accuracy, task completion |
| Response Performance | Retrieval latency, end-to-end response time |
| Reliability | Error handling and workflow success rate |

Actual evaluation results will be added after implementation.

## Project Structure

```text
research-assistant-agent/
├── app/
│   ├── agent/
│   ├── rag/
│   │   ├── ingestion.py
│   │   ├── chunking.py
│   │   ├── embeddings.py
│   │   ├── vector_store.py
│   │   └── pipeline.py
│   ├── tools/
│   │   ├── web_search.py
│   │   └── document_search.py
│   ├── api/
│   └── core/
├── data/
│   ├── uploads/
│   ├── processed/
│   └── faiss_index/
├── tests/
├── docs/
├── screenshots/
├── logs/
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/research-assistant-agent.git
cd research-assistant-agent
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file using `.env.example` as a reference.

Configure your Google Gemini and Tavily API keys locally. Never commit API keys.

### 5. Run tests

```bash
python -m pytest tests/ -v
```

Application execution instructions will be added after the backend and frontend are completed.

## Project Status

**Current Stage:** RAG Pipeline and Research Tools Completed.

**Next Milestone:** LangGraph Agent Orchestration and Gemini Tool Calling.

The project is actively under development. Features, architecture, and evaluation results will be updated as implementation progresses.

## Author

**Barnali Bhowmik**  
B.Tech – Computer Science and Engineering (AI & ML)
