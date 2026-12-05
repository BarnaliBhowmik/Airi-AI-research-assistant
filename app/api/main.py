
import logging
from functools import lru_cache
from pathlib import Path
from uuid import uuid4

from fastapi import FastAPI, File, HTTPException, UploadFile

from app.agent.graph import run_research
from app.api.schemas import (
    HealthResponse,
    ResearchRequest,
    ResearchResponse,
    UploadResponse,
)
from app.rag.pipeline import RAGPipeline
from app.tools.document_search import _get_rag_pipeline

logger = logging.getLogger(__name__)

PROJECT_ROOT = Path(__file__).resolve().parents[2]
UPLOAD_DIR = PROJECT_ROOT / "data" / "uploads"
INDEX_DIR = PROJECT_ROOT / "data" / "faiss_index"

MAX_FILE_SIZE = 20 * 1024 * 1024
ALLOWED_EXTENSIONS = {".pdf", ".txt"}

app = FastAPI(
    title="Research Assistant Agent API",
    description="API for document-based research using RAG and Gemini.",
    version="1.0.0",
)


@lru_cache(maxsize=1)
def get_ingestion_pipeline() -> RAGPipeline:
    """Create or load the persistent document ingestion pipeline."""
    pipeline = RAGPipeline(index_path=INDEX_DIR)

    index_file = INDEX_DIR / "index.faiss"
    metadata_file = INDEX_DIR / "documents.json"

    if index_file.exists() and metadata_file.exists():
        pipeline.load()

    return pipeline


@app.get("/health", response_model=HealthResponse)
def health_check():
    return {
        "status": "healthy",
        "service": "Research Assistant Agent API",
    }


@app.post("/documents/upload", response_model=UploadResponse)
async def upload_document(file: UploadFile = File(...)):
    """Upload and index a PDF or TXT document."""
    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="Uploaded file must have a filename.",
        )

    original_filename = Path(file.filename).name
    extension = Path(original_filename).suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Only PDF and TXT files are supported.",
        )

    content = await file.read(MAX_FILE_SIZE + 1)
    await file.close()

    if not content:
        raise HTTPException(
            status_code=400,
            detail="The uploaded file is empty.",
        )

    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="File size exceeds the 20 MB limit.",
        )

    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

    stored_filename = f"{uuid4().hex}_{original_filename}"
    file_path = UPLOAD_DIR / stored_filename

    try:
        file_path.write_bytes(content)

        pipeline = get_ingestion_pipeline()
        ingestion_result = pipeline.ingest_file(file_path)
        pipeline.save()

        _get_rag_pipeline.cache_clear()

        return {
            "message": "Document uploaded and indexed successfully.",
            "document_id": ingestion_result["document_id"],
            "filename": original_filename,
            "pages_loaded": ingestion_result["pages_loaded"],
            "chunks_created": ingestion_result["chunks_created"],
            "chunks_indexed": ingestion_result["chunks_indexed"],
            "total_indexed_chunks": ingestion_result["total_indexed_chunks"],
        }

    except (ValueError, FileNotFoundError) as error:
        file_path.unlink(missing_ok=True)

        raise HTTPException(
            status_code=400,
            detail=str(error),
        ) from error

    except Exception as error:
        file_path.unlink(missing_ok=True)
        logger.exception("Document ingestion failed.")

        raise HTTPException(
            status_code=500,
            detail="Document ingestion failed. Check server logs.",
        ) from error


@app.post("/research/ask", response_model=ResearchResponse)
def ask_research_question(request: ResearchRequest):
    """Answer a research question using the research assistant agent."""
    try:
        result = run_research(request.question)

        return {
            "question": request.question,
            "answer": result["answer"],
            "sources": result["sources"],
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error),
        ) from error

    except Exception as error:
        logger.exception("Research request failed.")

        raise HTTPException(
            status_code=500,
            detail="Research request failed. Check server logs.",
        ) from error
