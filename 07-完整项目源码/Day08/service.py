from schemas import Document

DOCUMENTS = [
    Document(id=1, title="平面度检测", text="模拟平面度检测规程"),
    Document(id=2, title="圆度检测", text="模拟圆度检测规程"),
    Document(id=3, title="平面度报告", text="模拟报告编制要求"),
]

def get_document(doc_id: int) -> Document | None:
    return next((d for d in DOCUMENTS if d.id == doc_id), None)

def search_documents(query: str, top_k: int) -> list[Document]:
    key = query.casefold()
    return [d for d in DOCUMENTS
            if key in (d.title + d.text).casefold()][:top_k]
