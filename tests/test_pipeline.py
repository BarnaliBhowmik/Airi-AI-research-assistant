
import numpy as np
import pytest

from app.rag.pipeline import RAGPipeline


class FakeEmbeddingGenerator:
    dimension = 3

    def _vector(self, text):
        text = text.lower()

        if "apple" in text:
            return np.array([1.0, 0.0, 0.0], dtype=np.float32)

        if "banana" in text:
            return np.array([0.0, 1.0, 0.0], dtype=np.float32)

        return np.array([0.0, 0.0, 1.0], dtype=np.float32)

    def embed_documents(self, texts):
        return np.array(
            [self._vector(text) for text in texts],
            dtype=np.float32,
        )

    def embed_query(self, query):
        return self._vector(query)


@pytest.fixture
def pipeline(tmp_path):
    return RAGPipeline(
        embedding_generator=FakeEmbeddingGenerator(),
        index_path=tmp_path / "faiss_index",
        chunk_size=200,
        chunk_overlap=20,
    )


def test_ingest_text_file(pipeline, tmp_path):
    file_path = tmp_path / "sample.txt"
    file_path.write_text(
        "Apple is a nutritious fruit.",
        encoding="utf-8",
    )

    result = pipeline.ingest_file(file_path)

    assert result["file_name"] == "sample.txt"
    assert result["pages_loaded"] == 1
    assert result["chunks_created"] >= 1
    assert result["chunks_indexed"] >= 1
    assert result["total_indexed_chunks"] >= 1


def test_search_after_ingestion(pipeline, tmp_path):
    file_path = tmp_path / "fruits.txt"
    file_path.write_text(
        "Apple is a nutritious fruit.",
        encoding="utf-8",
    )

    pipeline.ingest_file(file_path)

    results = pipeline.search("apple", k=1)

    assert len(results) == 1
    assert "Apple" in results[0][0].page_content


def test_save_and_reload_pipeline(pipeline, tmp_path):
    file_path = tmp_path / "fruits.txt"
    file_path.write_text(
        "Apple is a nutritious fruit.",
        encoding="utf-8",
    )

    pipeline.ingest_file(file_path)
    pipeline.save()

    new_pipeline = RAGPipeline(
        embedding_generator=FakeEmbeddingGenerator(),
        index_path=tmp_path / "faiss_index",
    )
    new_pipeline.load()

    results = new_pipeline.search("apple", k=1)

    assert len(results) == 1
    assert "Apple" in results[0][0].page_content


def test_ingest_directory(pipeline, tmp_path):
    documents_dir = tmp_path / "documents"
    documents_dir.mkdir()

    (documents_dir / "apple.txt").write_text(
        "Apple is a nutritious fruit.",
        encoding="utf-8",
    )
    (documents_dir / "banana.txt").write_text(
        "Banana is rich in potassium.",
        encoding="utf-8",
    )
    (documents_dir / "ignored.md").write_text(
        "This file should be ignored.",
        encoding="utf-8",
    )

    results = pipeline.ingest_directory(documents_dir)

    assert len(results) == 2
    assert pipeline.vector_store.index.ntotal >= 2


def test_missing_file(pipeline, tmp_path):
    with pytest.raises(FileNotFoundError):
        pipeline.ingest_file(tmp_path / "missing.txt")


def test_missing_directory(pipeline, tmp_path):
    with pytest.raises(FileNotFoundError):
        pipeline.ingest_directory(tmp_path / "missing_directory")


def test_empty_directory(pipeline, tmp_path):
    empty_dir = tmp_path / "empty"
    empty_dir.mkdir()

    results = pipeline.ingest_directory(empty_dir)

    assert results == []
    assert pipeline.vector_store.index.ntotal == 0
