
import sys
from pathlib import Path

# Add the project root to Python's import path.
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from app.agent.graph import get_agent


def main():
    query = (
        "Use the web_search tool to find the official LangGraph documentation. "
        "Explain briefly what LangGraph is and include the source URL."
    )

    print("\nStarting live agent test...\n")

    agent = get_agent()

    result = agent.invoke(
        {
            "messages": [
                {"role": "user", "content": query}
            ]
        }
    )

    messages = result.get("messages", [])
    tool_results_found = []

    for message in messages:
        message_type = type(message).__name__

        if message_type == "AIMessage":
            for call in getattr(message, "tool_calls", []):
                print(f"TOOL CALLED: {call['name']}")

        elif message_type == "ToolMessage":
            tool_results_found.append(message.name)
            print(f"TOOL EXECUTED: {message.name}")
            print(f"RESULT PREVIEW: {str(message.content)[:300]}\n")

    print("\n" + "=" * 60)
    print("LIVE AGENT TEST SUMMARY")
    print("=" * 60)
    print("Executed tools:", tool_results_found)

    if not tool_results_found:
        raise RuntimeError("The agent did not execute any tools.")

    print("\nFINAL RESEARCH RESPONSE\n")

    for message in reversed(messages):
        if type(message).__name__ == "AIMessage":
            content = message.content

            if isinstance(content, str):
                print(content)
            elif isinstance(content, list):
                for item in content:
                    if isinstance(item, dict) and "text" in item:
                        print(item["text"])
            break


if __name__ == "__main__":
    main()
