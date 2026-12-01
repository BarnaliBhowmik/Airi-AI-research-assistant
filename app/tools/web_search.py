
from dotenv import load_dotenv
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_core.tools import tool

load_dotenv()


@tool
def web_search(query: str) -> str:
    """Search the web for recent information relevant to a research query."""

    if not isinstance(query, str) or not query.strip():
        raise ValueError("Search query cannot be empty.")

    search_tool = TavilySearchResults(max_results=5)
    results = search_tool.invoke({"query": query.strip()})

    if not results:
        return "No relevant web search results were found."

    formatted_results = []

    for index, result in enumerate(results, start=1):
        title = result.get("title", "Untitled")
        url = result.get("url", "")
        content = result.get("content", "")
        score = result.get("score")

        formatted_results.append(
            f"Result {index}\n"
            f"Title: {title}\n"
            f"URL: {url}\n"
            f"Content: {content}\n"
            f"Relevance score: {score}\n"
        )

    return "\n".join(formatted_results)
