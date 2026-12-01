
from pathlib import Path

import pymupdf
from langchain_core.documents import Document


SUPPORTED_EXTENSIONS = {".pdf", ".txt"}


def load_document(file_path: str | Path) -> list[Document]:
    """
    Extract text from a PDF or TXT document.

    PDF:
        Returns one Document per non-empty page.

    TXT:
        Returns one Document containing the extracted text.

    Metadata:
        source: Original file path
        file_name: File name
        file_type: pdf or txt
        page: Page number (1-indexed)
    """

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Document not found: {path}")

    if not path.is_file():
        raise ValueError(f"Path is not a file: {path}")

    extension = path.suffix.lower()

    if extension not in SUPPORTED_EXTENSIONS:
        raise ValueError(
            f"Unsupported file format: {extension}. "
            f"Supported formats: {SUPPORTED_EXTENSIONS}"
        )

    documents = []

    if extension == ".pdf":

        try:
            with pymupdf.open(path) as pdf:

                for page_number, page in enumerate(pdf, start=1):

                    text = page.get_text("text").strip()

                    if not text:
                        continue

                    documents.append(
                        Document(
                            page_content=text,
                            metadata={
                                "source": str(path.resolve()),
                                "file_name": path.name,
                                "file_type": "pdf",
                                "page": page_number,
                            },
                        )
                    )

        except Exception as error:
            raise ValueError(
                f"Failed to read PDF {path.name}: {error}"
            ) from error

    elif extension == ".txt":

        text = None

        for encoding in ("utf-8-sig", "utf-8", "cp1252"):

            try:
                text = path.read_text(encoding=encoding)
                break

            except UnicodeDecodeError:
                continue

        if text is None:
            raise ValueError(
                f"Unable to decode text file: {path.name}"
            )

        text = text.strip()

        if text:
            documents.append(
                Document(
                    page_content=text,
                    metadata={
                        "source": str(path.resolve()),
                        "file_name": path.name,
                        "file_type": "txt",
                        "page": 1,
                    },
                )
            )

    if not documents:
        raise ValueError(
            f"No extractable text found in {path.name}"
        )

    return documents


def load_documents(
    directory_path: str | Path
) -> list[Document]:
    """
    Load all supported PDF and TXT files from a directory.
    """

    directory = Path(directory_path)

    if not directory.exists():
        raise FileNotFoundError(
            f"Directory not found: {directory}"
        )

    if not directory.is_dir():
        raise ValueError(
            f"Path is not a directory: {directory}"
        )

    all_documents = []

    files = sorted(
        file for file in directory.iterdir()
        if file.is_file()
        and file.suffix.lower() in SUPPORTED_EXTENSIONS
    )

    for file in files:
        all_documents.extend(load_document(file))

    return all_documents
