from fastapi import FastAPI, HTTPException, Query
from schemas import Document, SearchRequest, SearchResponse
from service import get_document, search_documents

app = FastAPI(title="模拟企业知识库 API", version="0.1.0")

@app.get("/")
def hello():
    return {"message": "Hello FastAPI"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/documents/{doc_id}", response_model=Document)
def document(doc_id: int):
    result = get_document(doc_id)
    if result is None:
        raise HTTPException(status_code=404, detail="document_not_found")
    return result

@app.get("/search", response_model=SearchResponse)
def query_search(query: str = Query(min_length=1, max_length=200),
                 top_k: int = Query(default=3, ge=1, le=10)):
    query = query.strip()
    if not query:
        raise HTTPException(status_code=422, detail="query must not be blank")
    results = search_documents(query, top_k)
    return SearchResponse(query=query, count=len(results), results=results)

@app.post("/search", response_model=SearchResponse)
def body_search(request: SearchRequest):
    results = search_documents(request.query, request.top_k)
    return SearchResponse(query=request.query, count=len(results), results=results)
