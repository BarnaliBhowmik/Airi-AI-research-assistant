
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from app.rag.pipeline import RAGPipeline


def main():
    pdf_path = PROJECT_ROOT / "data" / "uploads" / "research_paper.pdf"
    index_path = PROJECT_ROOT / "data" / "faiss_index"

    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    print("Initializing RAG pipeline...")

    pipeline = RAGPipeline(index_path=str(index_path))

    print(f"Ingesting: {pdf_path.name}")

    pipeline.ingest_file(str(pdf_path))

    print("Saving FAISS index...")

    pipeline.save()

    print("\nDocument ingestion completed successfully.")
    print(f"Source: {pdf_path}")
    print(f"FAISS index: {index_path}")


if __name__ == "__main__":
    main()
