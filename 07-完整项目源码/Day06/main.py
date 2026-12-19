from typing import Literal
from pydantic import BaseModel, ConfigDict, Field, ValidationError

class SearchRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True,
                              str_strip_whitespace=True)
    query: str = Field(min_length=1, max_length=500)
    top_k: int = Field(default=3, ge=1, le=20)
    mode: Literal["keyword", "vector"] = "vector"
    tags: list[str] = Field(default_factory=list)

def search(request: SearchRequest) -> list[str]:
    # 模拟检索，不连接真实知识库
    documents = ["模拟规程A", "模拟规程B", "模拟规程C"]
    return documents[:request.top_k]

def main() -> None:
    for raw in [{"query": "平面度", "top_k": 2},
                {"query": " ", "top_k": "2"}]:
        try:
            request = SearchRequest.model_validate(raw)
            print(request.model_dump_json())
            print(search(request))
        except ValidationError as exc:
            print([(e["loc"], e["type"]) for e in exc.errors()])

if __name__ == "__main__":
    main()
