
import json
from pathlib import Path
from typing import Sequence

import faiss
import numpy as np
from langchain_core.documents import Document

from app.rag.embeddings import EmbeddingGenerator


class VectorStore:
    """FAISS vector store for document chunk retrieval."""

    def __init__(self, embedding_generator: EmbeddingGenerator):
        if embedding_generator is None:
            raise ValueError("An embedding generator is required.")

        self.embedding_generator = embedding_generator
        self.dimension = embedding_generator.dimension
        self.index = faiss.IndexFlatIP(self.dimension)
        self.documents: list[Document] = []

    def add_documents(self, documents: Sequence[Document]) -> int:
        """Embed and add document chunks to the FAISS index."""
        if not documents:
            return 0

        if not all(isinstance(doc, Document) for doc in documents):
            raise TypeError("All items must be LangChain Document objects.")

        texts = [doc.page_content for doc in documents]

        if any(not text.strip() for text in texts):
            raise ValueError("Documents cannot contain empty text.")

        vectors = self.embedding_generator.embed_documents(texts)
        vectors = np.asarray(vectors, dtype=np.float32)

        expected_shape = (len(documents), self.dimension)
        if vectors.shape != expected_shape:
            raise ValueError(
                f"Expected embedding shape {expected_shape}, "
                f"received {vectors.shape}."
            )

        if not np.isfinite(vectors).all():
            raise ValueError("Embeddings contain invalid numeric values.")

        vectors = np.ascontiguousarray(vectors)
        self.index.add(vectors)
        self.documents.extend(documents)

        return len(documents)

    def similarity_search(
        self,
        query: str,
        k: int = 5,
    ) -> list[tuple[Document, float]]:
        """
        Return the top-k documents and their similarity scores.

        Embeddings are normalized, so inner product represents cosine
        similarity.
        """
        if not isinstance(query, str) or not query.strip():
            raise ValueError("Query must be a non-empty string.")

        if not isinstance(k, int) or isinstance(k, bool) or k < 1:
            raise ValueError("k must be a positive integer.")

        if self.index.ntotal == 0:
            return []

        query_vector = self.embedding_generator.embed_query(query)
        query_vector = np.asarray(query_vector, dtype=np.float32).reshape(1, -1)

        if query_vector.shape[1] != self.dimension:
            raise ValueError("Query embedding dimension does not match the index.")

        if not np.isfinite(query_vector).all():
            raise ValueError("Query embedding contains invalid numeric values.")

        query_vector = np.ascontiguousarray(query_vector)
        scores, indices = self.index.search(
            query_vector,
            min(k, self.index.ntotal),
        )

        results = []
        for score, index_position in zip(scores[0], indices[0]):
            if index_position == -1:
                continue

            results.append(
                (self.documents[index_position], float(score))
            )

        return results

    def save_local(self, folder_path: str | Path) -> None:
        """Persist the FAISS index and its document metadata."""
        folder = Path(folder_path)
        folder.mkdir(parents=True, exist_ok=True)

        index_path = folder / "index.faiss"
        documents_path = folder / "documents.json"

        faiss.write_index(self.index, str(index_path))

        payload = [
            {
                "page_content": doc.page_content,
                "metadata": doc.metadata,
            }
            for doc in self.documents
        ]

        with documents_path.open("w", encoding="utf-8") as file:
            json.dump(payload, file, ensure_ascii=False, indent=2)

    @classmethod
    def load_local(
        cls,
        folder_path: str | Path,
        embedding_generator: EmbeddingGenerator,
    ) -> "VectorStore":
        """Load a previously saved FAISS index."""
        folder = Path(folder_path)
        index_path = folder / "index.faiss"
        documents_path = folder / "documents.json"

        if not index_path.is_file() or not documents_path.is_file():
            raise FileNotFoundError(
                "FAISS index or document metadata file was not found."
            )

        index = faiss.read_index(str(index_path))

        if index.d != embedding_generator.dimension:
            raise ValueError(
                "Saved index dimension does not match the embedding model."
            )

        with documents_path.open("r", encoding="utf-8") as file:
            payload = json.load(file)

        if not isinstance(payload, list):
            raise ValueError("Invalid document metadata format.")

        documents = [
            Document(
                page_content=item["page_content"],
                metadata=item["metadata"],
            )
            for item in payload
        ]

        if index.ntotal != len(documents):
            raise ValueError(
                "FAISS index size does not match the stored document count."
            )

        store = cls(embedding_generator)
        store.index = index
        store.documents = documents

        return store
