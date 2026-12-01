
from dotenv import load_dotenv
from langchain_tavily import TavilySearch
from langchain_core.tools import tool

load_dotenv()


@tool
def web_search(query: str) -> str:
    """Search the web for recent information relevant to a research query."""

    if not isinstance(query, str) or not query.strip():
        raise ValueError("Search query cannot be empty.")

    search_tool = TavilySearch(max_results=5)
    raw_results = search_tool.invoke({"query": query.strip()})

    # TavilySearch may return a dictionary containing a "results" list.
    if isinstance(raw_results, dict):
        results = raw_results.get("results", [])

        if not results and raw_results.get("answer"):
            return str(raw_results["answer"])

    elif isinstance(raw_results, list):
        results = raw_results

    elif isinstance(raw_results, str):
        return raw_results or "No relevant web search results were found."

    else:
        return "No relevant web search results were found."

    if not results:
        return "No relevant web search results were found."

    formatted_results = []

    for index, result in enumerate(results, start=1):
        if isinstance(result, str):
            formatted_results.append(
                f"Result {index}\nContent: {result}\n"
            )
            continue

        if not isinstance(result, dict):
            continue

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

    if not formatted_results:
        return "No usable web search results were found."

    return "\n".join(formatted_results)
