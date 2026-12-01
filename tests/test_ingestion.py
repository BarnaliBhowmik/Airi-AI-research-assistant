
import pytest
import pymupdf

from app.rag.ingestion import load_document, load_documents


def create_test_pdf(path):
    """Create a small PDF with two pages for testing."""

    pdf = pymupdf.open()

    page1 = pdf.new_page()
    page1.insert_text((72, 72), "Research Assistant Agent")

    page2 = pdf.new_page()
    page2.insert_text((72, 72), "Retrieval Augmented Generation")

    pdf.save(path)
    pdf.close()


def test_load_pdf(tmp_path):

    pdf_path = tmp_path / "sample.pdf"
    create_test_pdf(pdf_path)

    documents = load_document(pdf_path)

    assert len(documents) == 2

    assert documents[0].metadata["page"] == 1
    assert documents[1].metadata["page"] == 2

    assert "Research Assistant" in documents[0].page_content


def test_load_txt(tmp_path):

    txt_path = tmp_path / "sample.txt"

    txt_path.write_text(
        "This is a document ingestion test.",
        encoding="utf-8"
    )

    documents = load_document(txt_path)

    assert len(documents) == 1

    assert "document ingestion" in documents[0].page_content

    assert documents[0].metadata["file_type"] == "txt"


def test_missing_file():

    with pytest.raises(FileNotFoundError):
        load_document("missing.pdf")


def test_unsupported_file(tmp_path):

    file_path = tmp_path / "sample.docx"
    file_path.write_text("Unsupported file")

    with pytest.raises(ValueError):
        load_document(file_path)


def test_empty_txt(tmp_path):

    file_path = tmp_path / "empty.txt"
    file_path.write_text("", encoding="utf-8")

    with pytest.raises(ValueError):
        load_document(file_path)


def test_load_multiple_documents(tmp_path):

    (tmp_path / "first.txt").write_text(
        "First document", encoding="utf-8"
    )

    (tmp_path / "second.txt").write_text(
        "Second document", encoding="utf-8"
    )

    documents = load_documents(tmp_path)

    assert len(documents) == 2
