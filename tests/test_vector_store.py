
import numpy as np
import pytest
from langchain_core.documents import Document

from app.rag.vector_store import VectorStore


class FakeEmbeddingGenerator:
    dimension = 3

    def _vector(self, text):
        text = text.lower()

        if "apple" in text:
            vector = [1.0, 0.0, 0.0]
        elif "banana" in text:
            vector = [0.0, 1.0, 0.0]
        else:
            vector = [0.0, 0.0, 1.0]

        return np.array(vector, dtype=np.float32)

    def embed_documents(self, texts):
        vectors = np.array(
            [self._vector(text) for text in texts],
            dtype=np.float32,
        )
        return vectors

    def embed_query(self, query):
        return self._vector(query)


@pytest.fixture
def embedding_generator():
    return FakeEmbeddingGenerator()


@pytest.fixture
def sample_documents():
    return [
        Document(
            page_content="Apple is a nutritious fruit.",
            metadata={"source": "fruit.txt", "page": 1},
        ),
        Document(
            page_content="Banana is rich in potassium.",
            metadata={"source": "fruit.txt", "page": 2},
        ),
        Document(
            page_content="Python is a programming language.",
            metadata={"source": "programming.txt", "page": 1},
        ),
    ]


def test_add_documents(embedding_generator, sample_documents):
    store = VectorStore(embedding_generator)

    added = store.add_documents(sample_documents)

    assert added == 3
    assert store.index.ntotal == 3
    assert len(store.documents) == 3


def test_empty_document_list(embedding_generator):
    store = VectorStore(embedding_generator)

    assert store.add_documents([]) == 0
    assert store.index.ntotal == 0


def test_retrieve_relevant_document(
    embedding_generator,
    sample_documents,
):
    store = VectorStore(embedding_generator)
    store.add_documents(sample_documents)

    results = store.similarity_search("apple", k=2)

    assert len(results) == 2
    assert "Apple" in results[0][0].page_content
    assert results[0][1] == pytest.approx(1.0)


def test_retrieval_preserves_metadata(
    embedding_generator,
    sample_documents,
):
    store = VectorStore(embedding_generator)
    store.add_documents(sample_documents)

    results = store.similarity_search("banana", k=1)

    document, score = results[0]

    assert document.metadata["source"] == "fruit.txt"
    assert document.metadata["page"] == 2
    assert score == pytest.approx(1.0)


def test_empty_index_returns_no_results(embedding_generator):
    store = VectorStore(embedding_generator)

    assert store.similarity_search("apple") == []


def test_invalid_query(embedding_generator):
    store = VectorStore(embedding_generator)

    with pytest.raises(ValueError):
        store.similarity_search("")


def test_invalid_k(embedding_generator):
    store = VectorStore(embedding_generator)

    with pytest.raises(ValueError):
        store.similarity_search("apple", k=0)


def test_save_and_reload(
    embedding_generator,
    sample_documents,
    tmp_path,
):
    store = VectorStore(embedding_generator)
    store.add_documents(sample_documents)

    store.save_local(tmp_path)

    loaded_store = VectorStore.load_local(
        tmp_path,
        embedding_generator,
    )

    assert loaded_store.index.ntotal == 3
    assert len(loaded_store.documents) == 3

    results = loaded_store.similarity_search("apple", k=1)

    assert "Apple" in results[0][0].page_content
    assert results[0][0].metadata["page"] == 1


def test_load_missing_index(embedding_generator, tmp_path):
    with pytest.raises(FileNotFoundError):
        VectorStore.load_local(tmp_path, embedding_generator)
