
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from app.rag.ingestion import load_document
from app.rag.chunking import chunk_documents


def main():
    pdf_path = PROJECT_ROOT / "data" / "uploads" / "research_paper.pdf"

    documents = load_document(str(pdf_path))

    print(f"\nTotal extracted pages: {len(documents)}")

    print("\n" + "=" * 70)
    print("PAGE 1: EXTRACTED TEXT")
    print("=" * 70)

    page_one = [
        doc for doc in documents
        if doc.metadata.get("page") == 1
    ]

    if not page_one:
        print("Page 1 was not extracted.")
    else:
        for doc in page_one:
            print(doc.page_content[:4000])

    chunks = chunk_documents(documents)

    print("\n" + "=" * 70)
    print("CHUNKING SUMMARY")
    print("=" * 70)

    print(f"Total chunks: {len(chunks)}")

    print("\nChunks from page 1:")

    page_one_chunks = [
        chunk for chunk in chunks
        if chunk.metadata.get("page") == 1
    ]

    for chunk in page_one_chunks:
        print(f"\nChunk ID: {chunk.metadata.get('chunk_id')}")
        print("-" * 50)
        print(chunk.page_content[:1200])


if __name__ == "__main__":
    main()
