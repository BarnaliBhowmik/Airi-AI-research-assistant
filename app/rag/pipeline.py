
from pathlib import Path
from uuid import uuid4

from app.rag.ingestion import load_document
from app.rag.chunking import chunk_documents
from app.rag.embeddings import EmbeddingGenerator
from app.rag.vector_store import VectorStore


class RAGPipeline:
    """End-to-end document ingestion, indexing, and retrieval pipeline."""

    def __init__(
        self,
        embedding_generator: EmbeddingGenerator | None = None,
        index_path: str | Path = "data/faiss_index",
        chunk_size: int = 800,
        chunk_overlap: int = 150,
    ):
        self.embedding_generator = (
            embedding_generator or EmbeddingGenerator()
        )
        self.index_path = Path(index_path)
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.vector_store = VectorStore(self.embedding_generator)

    def ingest_file(self, file_path: str | Path) -> dict:
        """Load, identify, chunk, and index one PDF or TXT file."""
        path = Path(file_path)
        document_id = str(uuid4())

        documents = load_document(path)

        # Associate every extracted page with its parent document.
        for document in documents:
            document.metadata["document_id"] = document_id

        chunks = chunk_documents(
            documents,
            chunk_size=self.chunk_size,
            chunk_overlap=self.chunk_overlap,
        )

        if not chunks:
            raise ValueError("No text chunks were generated from the file.")

        added_count = self.vector_store.add_documents(chunks)

        return {
            "document_id": document_id,
            "file_name": path.name,
            "pages_loaded": len(documents),
            "chunks_created": len(chunks),
            "chunks_indexed": added_count,
            "total_indexed_chunks": self.vector_store.index.ntotal,
        }

    def ingest_directory(self, directory_path: str | Path) -> list[dict]:
        """Load and index all supported PDF/TXT files in a directory."""
        directory = Path(directory_path)

        if not directory.exists():
            raise FileNotFoundError(f"Directory not found: {directory}")

        if not directory.is_dir():
            raise NotADirectoryError(f"Not a directory: {directory}")

        supported_files = sorted(
            path for path in directory.iterdir()
            if path.is_file() and path.suffix.lower() in {".pdf", ".txt"}
        )

        results = []
        for file_path in supported_files:
            results.append(self.ingest_file(file_path))

        return results

    def search(self, query: str, k: int = 5):
        """Search indexed chunks by semantic similarity."""
        return self.vector_store.similarity_search(query, k=k)

    def save(self) -> None:
        """Persist the current index."""
        self.vector_store.save_local(self.index_path)

    def load(self) -> None:
        """Load an existing index from disk."""
        self.vector_store = VectorStore.load_local(
            self.index_path,
            self.embedding_generator,
        )
