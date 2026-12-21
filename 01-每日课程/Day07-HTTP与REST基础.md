---
date: 2026-12-20
day: 7
tags: [Python, HTTP, REST, API, AI]
---
# Day07 HTTP 与 REST API 基础

[[学习首页]] · [[Day06-Python类型注解与数据校验]] · [[Day08-FastAPI从零入门]] · [[Day07-HTTP请求响应与REST契约]] · [[Day07-面试题]]

> 本课程为漏传补档，按原 Day07 的 HTTP/REST 主题和项目结构重建。仅使用公开模拟数据。

## 1. 学习目标与时间
周日必学 210 分钟：前置复习 15、HTTP 与 REST 65、Python 网络编程 45、项目 55、练习面试 30。选学内容不计入必学时间。
- 理解客户端、服务器、IP、端口、URL、HTTP 请求与响应。
- 区分 GET/POST、路径参数/查询参数/JSON 请求体、HTTP 状态码。
- 使用 Python 实现最小 HTTP 服务、编写客户端并验证错误输入。
- 为下一节 FastAPI 理解它代替了哪些重复工作。

## 2. 前置复习
Day04 的 JSON 文本与 Python 字典不同：json.dumps 将对象序列化为 JSON 字符串，json.loads 将 JSON 字符串或字节解析成对象；encode 把字符串变成字节，decode 反向转换。Day06 的 Pydantic 在代码运行时校验请求内容，不能替代用户授权。Day05 的虚拟环境避免污染系统 Python。

## 3. 基础精讲

### 3.1 客户端与服务器
客户端（Client）发起请求；服务器（Server）监听指定地址和端口，收到请求后处理并响应。服务器可以是另一台物理机器，也可以是本机运行的一个进程，不一定是专门的服务器电脑。

例如未来公司的 Qt 检测软件需要检索规程：Qt 界面收集参数 → Python 服务校验并调用检索逻辑 → 返回 JSON → Qt 展示结果。没有大模型也可以先把这条链路打通。

### 3.2 IP、端口和 URL
URL 示例：http://127.0.0.1:8000/documents?keyword=flatness
| 组成 | 含义 |
|---|---|
| http | 使用 HTTP 协议 |
| 127.0.0.1 | 回环地址，当前机器 |
| 8000 | 服务器监听的 TCP 端口 |
| /documents | 请求资源的路径 |
| ?keyword=flatness | 查询参数 |

IP 用于定位主机或网络接口，端口用于定位使用相应传输协议的服务端点。URL 还可能有主机名、片段等。本机地址 127.0.0.1 不能让另一台电脑直接访问本机服务。0.0.0.0 是常见 IPv4 监听地址，不是客户端实际访问目标；对外监听还需要考虑防火墙和访问权限。今天只绑定回环，避免暴露教学服务。
小练习：客户端使用 localhost:9000 但服务监听 8000，会发生什么？答案：连接可能被拒绝或访问到其他服务，不会自动找到 8000。

### 3.3 HTTP 请求报文
HTTP 是应用层协议。下面用 HTTP/1.1 的简化文本形式帮助理解；HTTP/2、HTTP/3 的线格式不同。
~~~http
GET /documents?keyword=flatness HTTP/1.1
Host: 127.0.0.1:8000
Accept: application/json

~~~
第一行是请求方法、请求目标、协议版本；后续是请求头；空行分隔头和可能存在的正文。Accept 表示期望的响应类型，Content-Type 表示当前消息正文的媒体类型。请求头不是业务 JSON 字段。
~~~http
POST /search HTTP/1.1
Host: 127.0.0.1:8000
Content-Type: application/json

{"query":"flatness","top_k":2}
~~~
上例省略消息长度等实际传输细节。不要手写 Content-Length 字符数量：实际长度以编码后的字节为单位。HTTP 客户端库会处理这些细节。

### 3.4 响应：状态行、头、正文
~~~http
HTTP/1.1 200 OK
Content-Type: application/json; charset=utf-8

{"count":2,"results":[]}
~~~
状态码反映请求处理结果，JSON 正文承载业务数据。客户端应先处理网络异常/状态码，再解码正文；不能因为收到响应就认为业务成功。
| 状态码 | 典型含义 |
|---|---|
| 200 | 请求成功 |
| 201 | 创建成功 |
| 204 | 成功但没有正文 |
| 400 | 请求格式或语法错误 |
| 401 | 未提供有效认证 |
| 403 | 已识别或理解请求，但服务器拒绝 |
| 404 | 资源或接口未找到 |
| 405 | 资源不支持该方法 |
| 413 | 正文过大 |
| 415 | 不支持的媒体类型 |
| 422 | 内容/参数不能按要求处理 |
| 429 | 请求过多 |
| 500 | 服务器内部错误 |
| 503 | 服务暂时不可用 |

本示例对非法 JSON 返回400，合法 JSON 但校验失败返回422；这是明确定义的教学契约，不是所有框架唯一做法。
小练习：为什么检索到0条记录可以返回200？因为检索本身成功，空列表是合法业务结果。

### 3.5 HTTP 方法、REST 和幂等性
REST 是一种架构风格，不是单独的网络协议。资源通常通过 URI 标识，HTTP 方法表达操作语义。
| 方法 | 常见用途 | 语义 |
|---|---|---|
| GET | 读取文档、查询结果 | 安全且幂等（语义） |
| POST | 创建文档、提交复杂检索 | 一般不保证幂等 |
| PUT | 替换指定资源 | 幂等 |
| PATCH | 局部更新 | 不保证幂等 |
| DELETE | 删除指定文档 | 幂等（最终效果） |

幂等指执行一次和执行多次对服务器的预期效果相同，不是每次响应都一样。不要对可能创建记录的 POST 盲目重试；需要幂等键、服务端去重或明确业务保证。GET 不应用于删除数据。POST 不是加密：网络安全依赖正确配置的 HTTPS、认证和授权。
例子：GET /documents/12 查询编号12；GET /documents?keyword=flatness 查询集合；POST /search 承载复杂检索条件；POST /documents 才可能创建文档。

### 3.6 查询参数、路径参数、请求体
路径参数例 /documents/12 中 12 是资源标识。查询参数 /documents?keyword=平面度 表达过滤、排序、分页等条件；中文和空格需要 URL 编码。请求体适合复杂对象。它们不是随意互换的，必须按接口契约选择。
~~~python
from urllib.parse import urlencode, urlparse, parse_qs

url = "/documents?" + urlencode({"keyword": "平面度", "limit": 2})
print(url)
parsed = urlparse(url)
print(parsed.path)
print(parse_qs(parsed.query))
~~~
输出路径 /documents；参数值解析成列表（同一键可出现多次）。urlencode 接收键值对，返回 URL 编码字符串。urlparse 将地址拆成组件；parse_qs 将查询字符串解析为字典，值为列表。默认 parse_qs 会忽略空值，keep_blank_values=True 可保留。

### 3.7 JSON、字节与 Content-Length
~~~python
import json
value = {"query": "平面度", "top_k": 2}
text = json.dumps(value, ensure_ascii=False)
raw = text.encode("utf-8")
print(type(text), type(raw))
print(len(text), len(raw))
print(json.loads(raw.decode("utf-8")))
~~~
输出 str、bytes 两种类型；包含中文使 UTF-8 字节数与字符数可能不同。服务器的 Content-Length 应使用 len(raw)，不能使用 len(text)。ensure_ascii=False 让中文直接显示，只影响表示，不影响 JSON 数据意义。
练习：为什么不能直接把字典写入网络流？网络发送字节，需要序列化和编码。

### 3.8 Python 最小 HTTP 服务
~~~python
from http.server import BaseHTTPRequestHandler, HTTPServer

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = b"Hello HTTP"
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

with HTTPServer(("127.0.0.1", 8000), Handler) as server:
    server.serve_forever()
~~~
BaseHTTPRequestHandler 是处理请求的基类；继承后重写 do_GET 方法（与 Qt 重写虚函数有相似思想），self 指当前请求处理实例。send_response 写响应状态；send_header 补头；end_headers 结束头；wfile.write 写字节。HTTPServer 构造函数接收地址与端口元组和处理类；serve_forever 等待请求，Ctrl+C 停止。打开浏览器 http://127.0.0.1:8000/ 预计看到 Hello HTTP。
此处的 http.server 只用于教学，不是面向生产的 Web 服务器。

### 3.9 用 Python 客户端调用
~~~python
from urllib.request import urlopen
with urlopen("http://127.0.0.1:8000/", timeout=5) as response:
    print(response.status)
    print(response.read().decode("utf-8"))
~~~
urlopen 创建请求并等待响应，timeout 限制某些阻塞网络操作的等待时间，不代表所有操作必然在5秒内结束；with 自动关闭响应资源。read() 读取字节，decode 转成字符串。若客户端碰到 HTTPError，仍可检查错误状态和错误正文；URLError 常表示连接或解析问题。不要吞掉错误或无条件无限重试。
演示 POST 请求时可构造 Request(url, data=raw, headers=..., method="POST")，发送 UTF-8 JSON 数据。

## 4. AI 实际用途
Ollama、外部 LLM、RAG 检索、Qt 客户端之间经常通过 HTTP+JSON 交互。理解方法、路径、参数、状态码后才能分辨 404（路径问题）、422（参数校验）、超时（网络或服务耗时）等异常。模型推理可能远超普通查询延迟，后续再学流式响应和取消；不要把重试和流式输出混为一谈。
企业服务还要加身份验证、权限过滤、日志脱敏、HTTPS或受控内网、限流及请求大小限制。

## 5. C++/Qt 对照
| Python | Qt/C++ |
|---|---|
| urllib.request.Request | QNetworkRequest |
| urlopen | QNetworkAccessManager::get/post（异步） |
| json.dumps、loads | QJsonDocument::toJson/fromJson |
| urlencode | QUrl、QUrlQuery |
| HTTP 响应状态 | QNetworkReply::attribute(QNetworkRequest::HttpStatusCodeAttribute) |
Qt GUI 不应同步阻塞主线程等待网络返回；使用 finished/errorOccurred 等信号，对具体 Qt 版本兼容性另行确认。

## 6. 进阶选学
HTTP 与 HTTPS、TCP 与 TLS 的职责；HTTP 无状态的含义、Cookie/Token 如何建立会话；连接复用、超时与幂等重试。浏览器同源策略/CORS 主要是浏览器机制，Qt 客户端不直接受同样的浏览器策略约束。先把同步请求模型学会，异步后续再学。

## 7. 独立项目：模拟企业知识库 HTTP 服务
目录：
- [server.py](../07-完整项目源码/Day07/server.py) — HTTP 路由、Pydantic 校验、模拟检索
- [client.py](../07-完整项目源码/Day07/client.py) — 标准库客户端，GET/POST 和错误处理
- [test_server.py](../07-完整项目源码/Day07/test_server.py) — 自动化测试
- [requirements.txt](../07-完整项目源码/Day07/requirements.txt) — Pydantic 依赖
使用模拟数据，通过包含关系查找标题和内容；不调用真实模型或向量库，不实现生产授权。

### server.py
~~~python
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
~~~

### client.py
~~~python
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
~~~

### test_server.py
~~~python
import json
import threading
import unittest
from http.client import HTTPConnection
from http.server import ThreadingHTTPServer
from server import Handler

class TestHTTP(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        cls.worker = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.worker.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.worker.join()

    def request(self, method, path, body=None, content_type="application/json"):
        conn = HTTPConnection("127.0.0.1", self.server.server_port, timeout=3)
        try:
            conn.request(method, path, body=body, headers={"Content-Type": content_type})
            res = conn.getresponse()
            return res.status, json.loads(res.read())
        finally:
            conn.close()

    def test_health(self):
        self.assertEqual(self.request("GET", "/health"), (200, {"status": "ok"}))

    def test_documents(self):
        status, data = self.request("GET", "/documents?keyword=%E5%B9%B3%E9%9D%A2%E5%BA%A6")
        self.assertEqual(status, 200)
        self.assertEqual(len(data["results"]), 2)

    def test_search(self):
        status, data = self.request("POST", "/search", json.dumps({"query": "平面度", "top_k": 1}))
        self.assertEqual((status, data["count"]), (200, 1))

    def test_no_match(self):
        status, data = self.request("POST", "/search", '{"query":"XYZ"}')
        self.assertEqual((status, data["count"]), (200, 0))

    def test_json_error(self):
        self.assertEqual(self.request("POST", "/search", "{")[0], 400)

    def test_validation(self):
        for data in [{"query": " "}, {"query": "A", "top_k": 0}, {"query":"A", "top_k":"3"}, {}]:
            with self.subTest(data=data):
                self.assertEqual(self.request("POST", "/search", json.dumps(data))[0], 422)

    def test_media_type(self):
        self.assertEqual(self.request("POST", "/search", "hello", "text/plain")[0], 415)

    def test_not_found(self):
        self.assertEqual(self.request("GET", "/missing")[0], 404)

if __name__ == "__main__":
    unittest.main()
~~~

### requirements.txt
~~~text
pydantic>=2,<3
~~~

### 运行与测试
在 Day07 目录创建虚拟环境，Windows PowerShell：
~~~powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe server.py
~~~
打开另一个终端（服务器持续运行），进入同一目录：
~~~powershell
.\.venv\Scripts\python.exe client.py
~~~
Linux 用 python3 -m venv .venv，再用 .venv/bin/python 替换 Windows 解释器路径。运行测试使用 .venv/bin/python -m unittest -v 或对应 Windows 路径。
预期 /health 状态200；GET 文档中文编码后返回两条平面度记录；POST top_k=1 返回一条；top_k=0 返回422。测试使用端口0自动分配临时端口，不依赖手动启动的服务；8个测试方法。注意 Pydantic 2.x，Python 3.10+。
关键步骤：Handler 根据路径分支 → 读取并限制正文长度 → UTF-8 解码 → JSON 解析 → Pydantic 校验 → 关键词匹配 → 统一 JSON 响应。ThreadingHTTPServer 为每个请求使用线程，当前演示数据只读，不代表所有共享状态都线程安全。

## 8. 分层练习与详细答案
1. 基础：给出 URL http://127.0.0.1:8000/documents?keyword=A 的端口和查询参数。答：8000，keyword=A；路径 /documents。
2. 基础：GET 与 POST 各用在哪里？答：GET 读取资源，POST 承载创建/处理或复杂查询；不能仅因 POST 有正文就认为数据保密。
3. 提高：发送 {"query":"平面度","top_k":0} 会发生什么？答：JSON 语法正确，Field(ge=1) 校验失败，项目返回422。
4. 提高：GET /missing 为何不是500？答：不存在路由属于未找到，不是服务内部异常。
5. 工程：限制 body 64KiB 的理由？答：避免无限读入资源；仍需超时、并发限制、反向代理等生产措施。
6. 挑战：客户端超时能直接重复 POST 创建任务吗？答：不能确定第一次是否完成；需要幂等键或查询任务状态等方案。

## 9. 常见错误及排查
ConnectionRefusedError/URLError：确认服务器终端保持运行、IP和端口正确。Address already in use：停止冲突进程或切换端口并同步修改客户端。JSONDecodeError：先看状态码和 Content-Type，确认响应确为 JSON。HTTP 422：核对字段名、类型、范围；日志只记录必要错误类型，不输出保密正文。中文乱码：确保 UTF-8 编解码和 URL 编码。不要将公司真实资料传给公开测试服务。

## 10. 场景面试
[[Day07-面试题]]：10道模拟社招题，先自己按现象—原因—方案—验证回答，再看参考答案。

## 11. 官方资源
- https://docs.python.org/3/library/http.server.html
- https://docs.python.org/3/library/urllib.request.html
- https://docs.python.org/3/library/urllib.parse.html
- https://www.rfc-editor.org/rfc/rfc9110
- https://docs.pydantic.dev/latest/

## 12. 总结和验收
- [ ] 能拆解 URL、HTTP 请求与响应
- [ ] 能明确 GET/POST 和状态码语义
- [ ] 能解释字典、JSON、字节及长度关系
- [ ] 能启动本机 HTTP 服务并调用
- [ ] 完成8项项目测试并解释非法输入分支
- [ ] 能回答至少5道面试题
