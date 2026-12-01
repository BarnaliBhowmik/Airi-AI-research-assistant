from functools import lru_cache

from langchain_core.tools import tool

from app.rag.pipeline import RAGPipeline


@lru_cache(maxsize=1)
def _get_rag_pipeline() -> RAGPipeline:
    """Load and cache the persisted RAG pipeline."""

    pipeline = RAGPipeline(index_path="data/faiss_index")
    pipeline.load()
    return pipeline


@tool
def document_search(query: str, k: int = 5) -> str:
    """Search uploaded documents for passages relevant to a research query."""

    if not isinstance(query, str) or not query.strip():
        raise ValueError("Search query cannot be empty.")

    if not isinstance(k, int) or isinstance(k, bool) or k < 1:
        raise ValueError("k must be a positive integer.")

    try:
        pipeline = _get_rag_pipeline()
    except FileNotFoundError:
        return (
            "No document index was found. Upload and index at least one "
            "PDF or TXT document before using document search."
        )

    results = pipeline.search(query.strip(), k=k)

    if not results:
        return "No relevant passages were found in the indexed documents."

    formatted_results = []

    for index, (document, score) in enumerate(results, start=1):
        metadata = document.metadata or {}

        source = metadata.get("file_name") or metadata.get("source", "Unknown")
        page = metadata.get("page")

        result = (
            f"Result {index}\n"
            f"Source: {source}\n"
        )

        if page is not None:
            result += f"Page: {page}\n"

        result += (
            f"Similarity score: {float(score):.4f}\n"
            f"Passage:\n{document.page_content}\n"
        )

        formatted_results.append(result)

    return "\n".join(formatted_results)