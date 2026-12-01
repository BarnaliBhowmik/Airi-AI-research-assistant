
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter


DEFAULT_CHUNK_SIZE = 800
DEFAULT_CHUNK_OVERLAP = 150


def chunk_documents(
    documents: list[Document],
    chunk_size: int = DEFAULT_CHUNK_SIZE,
    chunk_overlap: int = DEFAULT_CHUNK_OVERLAP,
) -> list[Document]:
    """
    Split documents into overlapping chunks.

    Preserves original metadata and adds:
        chunk_id
        chunk_index
        total_chunks

    Each input Document is split independently, preserving
    its original source and page metadata.
    """

    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than zero")

    if chunk_overlap < 0:
        raise ValueError("chunk_overlap cannot be negative")

    if chunk_overlap >= chunk_size:
        raise ValueError(
            "chunk_overlap must be smaller than chunk_size"
        )

    if not documents:
        return []

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=["\n\n", "\n", ". ", " ", ""],
        length_function=len,
        is_separator_regex=False,
    )

    all_chunks = []

    for document in documents:

        if not document.page_content.strip():
            continue

        chunks = splitter.split_text(document.page_content)

        total_chunks = len(chunks)

        for index, chunk_text in enumerate(chunks):

            metadata = document.metadata.copy()

            metadata.update({
                "chunk_id": f"{len(all_chunks):06d}",
                "chunk_index": index,
                "total_chunks": total_chunks,
            })

            chunk = Document(
                page_content=chunk_text,
                metadata=metadata,
            )

            all_chunks.append(chunk)

    return all_chunks
