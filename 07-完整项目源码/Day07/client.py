import json
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

BASE = "http://127.0.0.1:8000"

def call(path: str, data: dict | None = None):
    raw = None if data is None else json.dumps(data, ensure_ascii=False).encode("utf-8")
    request = Request(BASE + path, data=raw,
                      headers={"Content-Type": "application/json"} if raw is not None else {},
                      method="POST" if raw is not None else "GET")
    try:
        with urlopen(request, timeout=5) as response:
            return response.status, json.loads(response.read().decode("utf-8"))
    except HTTPError as exc:
        return exc.code, json.loads(exc.read().decode("utf-8"))
    except (URLError, TimeoutError) as exc:
        raise RuntimeError("服务不可达或超时，请检查地址、端口和服务状态") from exc

if __name__ == "__main__":
    print(call("/health"))
    print(call("/documents?" + urlencode({"keyword": "平面度"})))
    print(call("/search", {"query": "平面度", "top_k": 1}))
    print(call("/search", {"query": "平面度", "top_k": 0}))
