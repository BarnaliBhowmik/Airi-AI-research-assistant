
import pytest

from langchain_core.documents import Document
from app.rag.chunking import chunk_documents


def test_basic_chunking():

    document = Document(
        page_content="A" * 2000,
        metadata={"source": "research.pdf", "page": 1},
    )

    chunks = chunk_documents(
        [document],
        chunk_size=500,
        chunk_overlap=100,
    )

    assert len(chunks) > 1

    assert all(len(c.page_content) <= 500 for c in chunks)


def test_metadata_preservation():

    document = Document(
        page_content="Research content. " * 100,
        metadata={
            "source": "paper.pdf",
            "file_name": "paper.pdf",
            "file_type": "pdf",
            "page": 3,
        },
    )

    chunks = chunk_documents([document])

    assert len(chunks) > 0

    for chunk in chunks:
        assert chunk.metadata["source"] == "paper.pdf"
        assert chunk.metadata["page"] == 3
        assert chunk.metadata["file_type"] == "pdf"


def test_chunk_metadata():

    document = Document(
        page_content="Machine learning research. " * 100,
        metadata={"source": "paper.pdf", "page": 1},
    )

    chunks = chunk_documents([document])

    assert chunks[0].metadata["chunk_index"] == 0

    assert chunks[0].metadata["total_chunks"] == len(chunks)

    assert chunks[0].metadata["chunk_id"] == "000000"


def test_empty_document_list():

    assert chunk_documents([]) == []


def test_empty_document_content():

    document = Document(
        page_content="   ",
        metadata={"source": "empty.txt"},
    )

    assert chunk_documents([document]) == []


def test_invalid_chunk_size():

    document = Document(
        page_content="Some content",
        metadata={},
    )

    with pytest.raises(ValueError):
        chunk_documents([document], chunk_size=0)


def test_invalid_overlap():

    document = Document(
        page_content="Some content",
        metadata={},
    )

    with pytest.raises(ValueError):
        chunk_documents(
            [document],
            chunk_size=100,
            chunk_overlap=100,
        )
