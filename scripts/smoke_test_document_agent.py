
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from app.agent.graph import get_agent


def main():
    query = (
        "Using the uploaded IRGAN research paper, explain what problem "
        "IRGAN aims to solve by combining generative and discriminative "
        "information retrieval models. Explain in simple language, "
        "organize the answer with headings, and cite the relevant "
        "paper page numbers. If the retrieved evidence is insufficient, "
        "say so. Use document_search to retrieve the evidence."
    )

    print("\nStarting Gemini document-agent test...\n")

    agent = get_agent()

    result = agent.invoke({
        "messages": [
            {"role": "user", "content": query}
        ]
    })

    messages = result.get("messages", [])
    executed_tools = []

    for message in messages:
        message_type = type(message).__name__

        if message_type == "AIMessage":
            for call in getattr(message, "tool_calls", []):
                print(f"TOOL CALLED: {call['name']}")

        elif message_type == "ToolMessage":
            executed_tools.append(message.name)
            print(f"TOOL EXECUTED: {message.name}")

    print("\n" + "=" * 65)
    print("FINAL RESEARCH ANSWER")
    print("=" * 65)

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

    print("\n" + "=" * 65)
    print("EXECUTED TOOLS:", executed_tools)
    print("=" * 65)

    if "document_search" not in executed_tools:
        raise RuntimeError(
            "Gemini did not execute the document_search tool."
        )


if __name__ == "__main__":
    main()
