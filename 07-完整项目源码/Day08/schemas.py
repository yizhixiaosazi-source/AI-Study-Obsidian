from pydantic import BaseModel, ConfigDict, Field

class SearchRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True, str_strip_whitespace=True)
    query: str = Field(min_length=1, max_length=200)
    top_k: int = Field(default=3, ge=1, le=10)

class Document(BaseModel):
    id: int
    title: str
    text: str

class SearchResponse(BaseModel):
    query: str
    count: int
    results: list[Document]
