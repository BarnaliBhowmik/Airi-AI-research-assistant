
import os
from functools import lru_cache

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_core.messages import ToolMessage
from langchain_google_genai import ChatGoogleGenerativeAI

from app.tools.document_search import document_search
from app.tools.web_search import web_search

load_dotenv()

SYSTEM_PROMPT = """
You are an intelligent research assistant.

Your responsibility is to answer research questions using available tools
and provide accurate, structured, evidence-backed responses.

Available tools:

1. document_search:
   Search uploaded PDF and TXT documents for relevant information.
   Use this when the question relates to uploaded documents or their contents.

2. web_search:
   Search the internet for relevant and recent information.
   Use this when external information, recent developments, or additional
   research sources are needed.

Instructions:

- Understand the user's research question before selecting tools.
- Use the appropriate tool whenever external evidence is needed.
- Use both tools when combining uploaded documents with web research
  would improve the answer.
- Do not invent search results, facts, URLs, or citations.
- Distinguish retrieved evidence from your own explanation.
- If the available evidence is insufficient, explicitly say so.
- Organize research answers using clear headings and concise explanations.
- Include source URLs when they are available in tool results.
- Never claim that you searched a source unless the corresponding tool
  was actually executed.
- Base factual claims on information returned by the tools.
- Never invent technical details or overstate research findings.
- Explain technical concepts in clear, accessible language.
- Distinguish the generator's role from the discriminator's role accurately.
- Cite page numbers only when supported by retrieved document metadata.
- Do not present generated or sampled documents as necessarily negative examples.
- If evidence is incomplete or conflicting, disclose the limitation.
- Avoid unnecessary repetition and overly long answers.
"""


def _build_llm():
    """Initialize the configured Gemini language model."""
    api_key = os.getenv("GOOGLE_API_KEY")
    model_name = os.getenv("GOOGLE_MODEL")

    if not api_key:
        raise ValueError("GOOGLE_API_KEY is not configured.")

    if not model_name:
        raise ValueError("GOOGLE_MODEL is not configured.")

    return ChatGoogleGenerativeAI(
        model=model_name,
        google_api_key=api_key,
        temperature=0,
    )


def build_agent():
    """Create the research agent with document and web search tools."""
    llm = _build_llm()

    return create_agent(
        model=llm,
        tools=[document_search, web_search],
        system_prompt=SYSTEM_PROMPT,
        name="research_assistant",
    )


@lru_cache(maxsize=1)
def get_agent():
    """Return a cached research agent."""
    return build_agent()


def _extract_document_sources(messages: list) -> list[dict]:
    """Extract source artifacts from executed document-search tool calls."""
    sources = []
    seen = set()

    for message in messages:
        if not isinstance(message, ToolMessage):
            continue

        if message.name != "document_search":
            continue

        artifact = message.artifact

        if not isinstance(artifact, list):
            continue

        for source in artifact:
            if not isinstance(source, dict):
                continue

            key = (
                source.get("filename"),
                source.get("page"),
                source.get("passage"),
            )

            if key in seen:
                continue

            seen.add(key)
            sources.append(source)

    return sources


def _extract_answer_content(content) -> str:
    """Convert the final assistant message content into readable text."""
    if isinstance(content, str):
        return content

    if isinstance(content, list):
        text_parts = [
            item["text"]
            for item in content
            if isinstance(item, dict)
            and isinstance(item.get("text"), str)
        ]
        return "\n".join(text_parts)

    return str(content)


def run_research(query: str) -> dict:
    """Execute research and return the answer with retrieved document sources."""
    if not isinstance(query, str) or not query.strip():
        raise ValueError("Research query cannot be empty.")

    agent = get_agent()

    result = agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": query.strip(),
                }
            ]
        }
    )

    messages = result.get("messages", [])

    if not messages:
        raise RuntimeError("The research agent returned no messages.")

    answer = _extract_answer_content(messages[-1].content)
    sources = _extract_document_sources(messages)

    return {
        "answer": answer,
        "sources": sources,
    }
