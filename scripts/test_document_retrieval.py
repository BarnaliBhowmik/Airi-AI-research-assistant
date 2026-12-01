
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from app.rag.pipeline import RAGPipeline


def main():
    index_path = PROJECT_ROOT / "data" / "faiss_index"

    pipeline = RAGPipeline(index_path=str(index_path))
    pipeline.load()

    query = input("\nResearch question: ").strip()

    if not query:
        raise ValueError("Question cannot be empty.")

    results = pipeline.search(query, k=10)

    print("\n" + "=" * 65)
    print("RETRIEVAL RESULTS")
    print("=" * 65)

    if not results:
        print("No relevant passages found.")
        return

    for index, (document, score) in enumerate(results, start=1):
        metadata = document.metadata or {}

        print(f"\n[{index}] {metadata.get('file_name', 'Unknown source')}")
        print(
            f"Page: {metadata.get('page', 'N/A')} | "
            f"Similarity: {score:.4f}"
        )
        print("-" * 65)

        passage = " ".join(document.page_content.split())
        print(passage[:900])

    print("\n" + "=" * 65)
    print(f"Retrieved {len(results)} passages for your question.")
    print("=" * 65)


if __name__ == "__main__":
    main()
