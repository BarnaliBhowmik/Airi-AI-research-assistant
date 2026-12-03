
from unittest.mock import patch

import pytest
from langchain_core.documents import Document

from app.tools.document_search import document_search


def test_document_search_returns_formatted_results():
    mock_results = [
        (
            Document(
                page_content="RAG combines retrieval with language generation.",
                metadata={
                    "file_name": "research_paper.pdf",
                    "page": 2,
                },
            ),
            0.87,
        )
    ]

    mock_pipeline = type("MockPipeline", (), {
        "search": lambda self, query, k: mock_results
    })()

    with patch(
        "app.tools.document_search._get_rag_pipeline",
        return_value=mock_pipeline,
    ):
        result = document_search.invoke({"query": "What is RAG?"})

    assert isinstance(result, str)
    assert "RAG combines retrieval" in result
    assert "research_paper.pdf" in result
    assert "Page: 2" in result
    assert "0.8700" in result


def test_document_search_handles_no_results():
    mock_pipeline = type("MockPipeline", (), {
        "search": lambda self, query, k: []
    })()

    with patch(
        "app.tools.document_search._get_rag_pipeline",
        return_value=mock_pipeline,
    ):
        result = document_search.invoke({"query": "unknown topic"})

    assert "No relevant passages" in result


def test_document_search_handles_missing_index():
    with patch(
        "app.tools.document_search._get_rag_pipeline",
        side_effect=FileNotFoundError,
    ):
        result = document_search.invoke({"query": "research question"})

    assert "No document index was found" in result


def test_document_search_rejects_empty_query():
    with pytest.raises(ValueError):
        document_search.invoke({"query": " "})


def test_document_search_rejects_invalid_k():
    with pytest.raises(ValueError):
        document_search.invoke({"query": "RAG", "k": 0})
