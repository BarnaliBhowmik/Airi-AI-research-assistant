
from unittest.mock import MagicMock, patch

import pytest
from langchain_core.messages import ToolMessage

from app.agent.graph import (
    SYSTEM_PROMPT,
    build_agent,
    get_agent,
    run_research,
)


def test_build_agent_registers_both_tools():
    with patch("app.agent.graph._build_llm"):
        with patch("app.agent.graph.create_agent") as mock_create:
            mock_create.return_value = MagicMock()

            build_agent()

            kwargs = mock_create.call_args.kwargs
            tool_names = [tool.name for tool in kwargs["tools"]]

            assert "document_search" in tool_names
            assert "web_search" in tool_names
            assert kwargs["system_prompt"] == SYSTEM_PROMPT
            assert kwargs["name"] == "research_assistant"


def test_run_research_returns_answer_and_empty_sources():
    mock_agent = MagicMock()
    mock_agent.invoke.return_value = {
        "messages": [
            MagicMock(
                content="Research response generated successfully."
            )
        ]
    }

    with patch("app.agent.graph.get_agent", return_value=mock_agent):
        response = run_research("Explain retrieval augmented generation.")

    assert response["answer"] == "Research response generated successfully."
    assert response["sources"] == []


def test_run_research_handles_list_content():
    mock_agent = MagicMock()
    mock_agent.invoke.return_value = {
        "messages": [
            MagicMock(
                content=[
                    {"type": "text", "text": "First section."},
                    {"type": "text", "text": "Second section."},
                ]
            )
        ]
    }

    with patch("app.agent.graph.get_agent", return_value=mock_agent):
        response = run_research("Explain RAG.")

    assert response["answer"] == "First section.\nSecond section."
    assert response["sources"] == []


def test_run_research_extracts_document_sources():
    source = {
        "filename": "research_paper.pdf",
        "page": 5,
        "similarity": 0.91,
        "passage": "Retrieved supporting evidence.",
    }

    tool_message = ToolMessage(
        content="Retrieved supporting evidence.",
        name="document_search",
        tool_call_id="test-call-1",
        artifact=[source],
    )

    mock_agent = MagicMock()
    mock_agent.invoke.return_value = {
        "messages": [
            tool_message,
            MagicMock(content="Research answer with evidence."),
        ]
    }

    with patch("app.agent.graph.get_agent", return_value=mock_agent):
        response = run_research("Explain the paper's contribution.")

    assert response["answer"] == "Research answer with evidence."
    assert response["sources"] == [source]


def test_run_research_rejects_empty_query():
    with pytest.raises(ValueError):
        run_research(" ")


def test_run_research_rejects_non_string_query():
    with pytest.raises(ValueError):
        run_research(None)


def test_run_research_handles_missing_messages():
    mock_agent = MagicMock()
    mock_agent.invoke.return_value = {"messages": []}

    with patch("app.agent.graph.get_agent", return_value=mock_agent):
        with pytest.raises(RuntimeError):
            run_research("Explain RAG.")
