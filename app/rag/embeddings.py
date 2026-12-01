
from typing import Sequence

import numpy as np
from sentence_transformers import SentenceTransformer


DEFAULT_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


class EmbeddingGenerator:
    """
    Generate dense text embeddings using Sentence Transformers.

    Default execution device: CPU.

    Features:
    - Batch document embedding
    - Query embedding
    - L2 normalization
    - Input validation
    - Embedding dimension tracking
    """

    def __init__(
        self,
        model_name: str = DEFAULT_MODEL_NAME,
        device: str = "cpu",
        batch_size: int = 32,
    ):
        if not model_name.strip():
            raise ValueError("model_name cannot be empty")

        if batch_size <= 0:
            raise ValueError("batch_size must be positive")

        self.model_name = model_name
        self.device = device
        self.batch_size = batch_size

        print(f"Loading embedding model: {model_name}")

        self.model = SentenceTransformer(
            model_name,
            device=device,
        )

        self.dimension = self.model.get_embedding_dimension()

        if self.dimension is None:
            raise RuntimeError(
                "Unable to determine embedding dimension"
            )

        print(f"Embedding dimension: {self.dimension}")
        print(f"Execution device: {device}")

    def _encode(self, texts: Sequence[str]) -> np.ndarray:
        """
        Generate normalized embeddings for a sequence of texts.
        """

        if isinstance(texts, str):
            raise TypeError(
                "Expected a sequence of strings, not a single string"
            )

        if not texts:
            return np.empty(
                (0, self.dimension),
                dtype=np.float32,
            )

        if any(not isinstance(text, str) for text in texts):
            raise TypeError("All inputs must be strings")

        if any(not text.strip() for text in texts):
            raise ValueError("Input texts cannot be empty")

        embeddings = self.model.encode(
            list(texts),
            batch_size=self.batch_size,
            show_progress_bar=False,
            convert_to_numpy=True,
            normalize_embeddings=True,
        )

        embeddings = np.asarray(
            embeddings,
            dtype=np.float32,
        )

        if embeddings.shape != (len(texts), self.dimension):
            raise RuntimeError(
                f"Unexpected embedding shape: {embeddings.shape}"
            )

        if not np.isfinite(embeddings).all():
            raise RuntimeError(
                "Embedding output contains non-finite values"
            )

        return embeddings

    def embed_documents(
        self,
        texts: Sequence[str],
    ) -> np.ndarray:
        """
        Generate embeddings for document chunks.
        """

        return self._encode(texts)

    def embed_query(self, query: str) -> np.ndarray:
        """
        Generate an embedding for a single search query.
        """

        if not isinstance(query, str):
            raise TypeError("Query must be a string")

        if not query.strip():
            raise ValueError("Query cannot be empty")

        return self._encode([query])[0]

