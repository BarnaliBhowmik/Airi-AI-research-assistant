
from functools import lru_cache

from langchain_core.tools import tool

from app.rag.pipeline import RAGPipeline


@lru_cache(maxsize=1)
def _get_rag_pipeline() -> RAGPipeline:
    """Load and cache the persisted RAG pipeline."""
    pipeline = RAGPipeline(index_path="data/faiss_index")
    pipeline.load()
    return pipeline


def search_documents(query: str, k: int = 5) -> list[dict]:
    """Retrieve document passages with their original source metadata."""
    if not isinstance(query, str) or not query.strip():
        raise ValueError("Search query cannot be empty.")

    if not isinstance(k, int) or isinstance(k, bool) or k < 1:
        raise ValueError("k must be a positive integer.")

    try:
        pipeline = _get_rag_pipeline()
    except FileNotFoundError:
        return []

    results = pipeline.search(query.strip(), k=k)

    return [
        {
            "filename": (
                (document.metadata or {}).get("file_name")
                or (document.metadata or {}).get("source")
                or "Unknown"
            ),
            "page": (document.metadata or {}).get("page"),
            "similarity": float(score),
            "passage": document.page_content,
        }
        for document, score in results
    ]


@tool(response_format="content_and_artifact")
def document_search(query: str, k: int = 5) -> tuple[str, list[dict]]:
    """Search uploaded PDF and TXT documents for relevant passages."""
    sources = search_documents(query, k)

    if not sources:
        try:
            _get_rag_pipeline()
        except FileNotFoundError:
            return (
                "No document index was found. Upload and index at least one "
                "PDF or TXT document before using document search.",
                [],
            )

        return (
            "No relevant passages were found in the indexed documents.",
            [],
        )

    formatted_results = []

    for index, source in enumerate(sources, start=1):
        result = (
            f"Result {index}\n"
            f"Source: {source['filename']}\n"
        )

        if source["page"] is not None:
            result += f"Page: {source['page']}\n"

        result += (
            f"Similarity score: {source['similarity']:.4f}\n"
            f"Passage:\n{source['passage']}\n"
        )

        formatted_results.append(result)

    return "\n".join(formatted_results), sources
