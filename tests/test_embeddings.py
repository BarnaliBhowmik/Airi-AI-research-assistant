
import numpy as np
import pytest

from app.rag.embeddings import EmbeddingGenerator


@pytest.fixture(scope="module")
def embedder():

    return EmbeddingGenerator(
        model_name="sentence-transformers/all-MiniLM-L6-v2",
        device="cpu",
        batch_size=16,
    )


def test_model_dimension(embedder):

    assert embedder.dimension == 384


def test_document_embeddings(embedder):

    texts = [
        "Machine learning is a branch of artificial intelligence.",
        "Deep learning uses neural networks.",
    ]

    embeddings = embedder.embed_documents(texts)

    assert embeddings.shape == (2, 384)
    assert embeddings.dtype == np.float32


def test_query_embedding(embedder):

    embedding = embedder.embed_query(
        "What is machine learning?"
    )

    assert embedding.shape == (384,)
    assert embedding.dtype == np.float32


def test_embedding_normalization(embedder):

    embeddings = embedder.embed_documents([
        "Artificial intelligence research",
        "Natural language processing",
    ])

    norms = np.linalg.norm(embeddings, axis=1)

    assert np.allclose(norms, 1.0, atol=1e-5)


def test_empty_document_list(embedder):

    embeddings = embedder.embed_documents([])

    assert embeddings.shape == (0, 384)


def test_empty_query(embedder):

    with pytest.raises(ValueError):
        embedder.embed_query("")


def test_invalid_input_type(embedder):

    with pytest.raises(TypeError):
        embedder.embed_documents("This is not a list")


def test_empty_document_text(embedder):

    with pytest.raises(ValueError):
        embedder.embed_documents(["Valid text", "   "])


def test_semantic_similarity(embedder):

    embeddings = embedder.embed_documents([
        "A doctor examines a patient's chest X-ray.",
        "A physician analyzes a medical radiograph.",
        "A football player scores a goal.",
    ])

    similarity_medical = float(
        np.dot(embeddings[0], embeddings[1])
    )

    similarity_unrelated = float(
        np.dot(embeddings[0], embeddings[2])
    )

    print("Medical similarity:", similarity_medical)
    print("Unrelated similarity:", similarity_unrelated)

    assert similarity_medical > similarity_unrelated

