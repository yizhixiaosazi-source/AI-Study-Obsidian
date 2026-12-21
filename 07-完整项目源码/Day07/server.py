from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs
import json
from pydantic import BaseModel, ConfigDict, Field, ValidationError

# 公开模拟内容，不连接真实知识库。
DOCUMENTS = [
    {"id": 1, "title": "平面度检测", "text": "模拟平面度检测规程"},
    {"id": 2, "title": "圆度检测", "text": "模拟圆度检测规程"},
    {"id": 3, "title": "平面度报告", "text": "模拟报告编制要求"},
]

class SearchRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True, str_strip_whitespace=True)
    query: str = Field(min_length=1, max_length=200)
    top_k: int = Field(default=3, ge=1, le=10)

def search(request: SearchRequest) -> list[dict]:
    key = request.query.casefold()
    return [d for d in DOCUMENTS
            if key in (d["title"] + d["text"]).casefold()][:request.top_k]

class Handler(BaseHTTPRequestHandler):
    def send_json(self, status: int, data: dict) -> None:
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path == "/health":
            self.send_json(200, {"status": "ok"})
        elif parsed.path == "/documents":
            params = parse_qs(parsed.query, keep_blank_values=True)
            keyword = params.get("keyword", [""])[0].strip().casefold()
            results = [d for d in DOCUMENTS if keyword in d["title"].casefold()]
            self.send_json(200, {"results": results})
        else:
            self.send_json(404, {"error": "not_found"})

    def do_POST(self):
        if urlparse(self.path).path != "/search":
            self.send_json(404, {"error": "not_found"})
            return
        if self.headers.get_content_type() != "application/json":
            self.send_json(415, {"error": "unsupported_media_type"})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if length < 1:
                raise ValueError("empty body")
        except ValueError:
            self.send_json(400, {"error": "invalid_length"})
            return
        if length > 64 * 1024:
            self.send_json(413, {"error": "body_too_large"})
            return
        try:
            data = json.loads(self.rfile.read(length).decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            self.send_json(400, {"error": "invalid_json"})
            return
        try:
            request = SearchRequest.model_validate(data)
        except ValidationError as exc:
            self.send_json(422, {"error": "validation_error",
                "details": [{"loc": e["loc"], "type": e["type"]} for e in exc.errors()]})
            return
        results = search(request)
        self.send_json(200, {"query": request.query, "results": results, "count": len(results)})

if __name__ == "__main__":
    # 仅限本机学习；生产环境不使用 http.server。
    with ThreadingHTTPServer(("127.0.0.1", 8000), Handler) as server:
        print("HTTP demo: http://127.0.0.1:8000")
        server.serve_forever()
