
from unittest.mock import patch

import pytest

from app.tools.web_search import web_search


def test_web_search_returns_formatted_results():
    mock_results = [
        {
            "title": "Research Paper",
            "url": "https://example.com/paper",
            "content": "This paper discusses retrieval augmented generation.",
            "score": 0.95,
        }
    ]

    with patch(
        "app.tools.web_search.TavilySearch"
    ) as mock_search:
        mock_search.return_value.invoke.return_value = mock_results

        result = web_search.invoke({"query": "RAG research"})

    assert "Research Paper" in result
    assert "https://example.com/paper" in result
    assert "retrieval augmented generation" in result
    mock_search.return_value.invoke.assert_called_once_with(
        {"query": "RAG research"}
    )


def test_web_search_handles_no_results():
    with patch(
        "app.tools.web_search.TavilySearch"
    ) as mock_search:
        mock_search.return_value.invoke.return_value = []

        result = web_search.invoke({"query": "unknown topic"})

    assert "No relevant web search results" in result


def test_web_search_rejects_empty_query():
    with pytest.raises(ValueError):
        web_search.invoke({"query": " "})
