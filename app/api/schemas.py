from pydantic import BaseModel, Field


class HealthResponse(BaseModel):
    status: str
    service: str


class UploadResponse(BaseModel):
    message: str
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


class ResearchResponse(BaseModel):
    question: str
    answer: str