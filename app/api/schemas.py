
from pydantic import BaseModel, Field


class HealthResponse(BaseModel):
    status: str
    service: str


class UploadResponse(BaseModel):
    message: str
    document_id: str
    filename: str
    pages_loaded: int
    chunks_created: int
    chunks_indexed: int
    total_indexed_chunks: int


class ResearchRequest(BaseModel):
    question: str = Field(
        ...,
        min_length=3,
        max_length=2000,
        description="Research question about uploaded documents.",
    )


class SourceCitation(BaseModel):
    filename: str
    page: int | None = None
    similarity: float
    passage: str


class ResearchResponse(BaseModel):
    question: str
    answer: str
    sources: list[SourceCitation] = Field(default_factory=list)
