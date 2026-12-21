---
date: 2026-12-21
day: 8
tags: [Python, FastAPI, REST, Pydantic, AI]
---
# Day08 FastAPI 从零入门

[[学习首页]] · [[Day07-HTTP与REST基础]] · [[Day08-FastAPI路由与数据契约]] · [[Day08-面试题]] · 下一课：FastAPI 后续进阶

> 本课程为漏传补档，按原 Day08 课程与独立项目结构重建，仅使用模拟数据。

## 1. 学习目标与时间
工作日必学120分钟：复习10、框架基础35、路由与参数25、独立项目35、练习面试15；进阶与剩余面试题周末选学。
- 理解 FastAPI 和 Uvicorn、ASGI、Pydantic 的关系。
- 从零启动一个 Web API，使用浏览器和 Swagger 调用。
- 掌握路由、GET/POST、路径/查询/请求体参数与响应模型。
- 将昨天手动实现的 HTTP 服务整理成可测试、可维护的 FastAPI 项目。

## 2. 前置复习
Day01 字典、字符串和列表；Day02 函数、return、import；Day03 类与继承；Day04 JSON 和异常；Day05 虚拟环境；Day06 类型注解/Pydantic；Day07 HTTP 请求与响应。昨天 http.server 需要自己解析路径、正文、写响应头。今天框架自动执行常见工作。

## 3. 基础精讲
### 3.1 FastAPI 是什么？
FastAPI 是用于构建 Web API 的 Python 后端框架。框架提前实现通用功能，让开发者按约定组织业务代码，专注于接口和业务逻辑。
| 技术 | 职责 |
|---|---|
| Qt | 界面、用户交互、桌面端网络请求 |
| Uvicorn | ASGI 服务器，监听网络请求 |
| FastAPI | 路由、参数解析、校验、接口文档 |
| Pydantic | 数据模型与运行时校验 |
| Ollama | 本地模型推理 |
| LangChain/LangGraph | 组织 LLM 应用流程 |

~~~mermaid
flowchart TD
  A["Qt 桌面客户端"] <-->|HTTP / JSON| B["Uvicorn"]
  B <-->|ASGI| C["FastAPI + Pydantic"]
  C <--> D["Python 业务函数"]
  D --> E["模拟知识库 / 后续 Ollama"]
~~~
所以你不需要放弃 Qt，未来可以让 Qt 继续负责界面，Python 负责 AI 后端。

### 3.2 FastAPI、Uvicorn、ASGI
ASGI（Asynchronous Server Gateway Interface）是服务器与 Python 应用交互的接口规范，不是一个需单独启动的服务器。Uvicorn 是实现这套接口的服务器，接收网络请求并把请求交给应用；FastAPI 是应用框架，基于 Starlette 的 Web 能力和 Pydantic 的数据校验。今天只学习职责，不用研究协议源码。

### 3.3 安装依赖
建议 Python 3.11 或3.12。创建项目：
~~~powershell
mkdir Day08
cd Day08
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install fastapi uvicorn httpx
.\.venv\Scripts\python.exe -m pip show fastapi
~~~
Linux：
~~~bash
python3 -m venv .venv
.venv/bin/python -m pip install fastapi uvicorn httpx
~~~
venv 隔离依赖；python -m pip 保证 pip 使用对应解释器。fastapi 是框架，uvicorn 是服务器，httpx 用于客户端与测试。公司离线电脑要在联网机器准备匹配目标系统、CPU 架构、Python 版本的 wheel，传入经审查的依赖；不可直接假设联网。

### 3.4 第一个程序
main.py：
~~~python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def hello():
    return {"message": "Hello FastAPI"}
~~~
小写 fastapi 是模块，大写 FastAPI 是类。FastAPI() 创建应用对象，变量 app 引用该对象。@app.get("/") 是路由装饰器，注册下方函数到 GET /。def 定义函数；return 返回 Python 字典，FastAPI 把它变成 JSON 响应。函数名称 hello 与请求路径没有直接绑定，它由装饰器确定。

### 3.5 启动程序
~~~powershell
.\.venv\Scripts\python.exe -m uvicorn main:app --reload
~~~
main 表示 main.py 模块名（不带.py）；冒号分隔模块与应用对象；app 是模块中的应用变量；--reload 用于开发时检测代码变化自动重启，不建议生产部署使用。
如果文件改名 server.py，变量 api = FastAPI()，启动应为 uvicorn server:api --reload。
预期终端显示服务监听 http://127.0.0.1:8000；打开 / 返回 {"message":"Hello FastAPI"}。打开 /docs 可见交互式 Swagger UI，/openapi.json 是机器可读的 OpenAPI 描述，/redoc 是另一种文档页面（默认配置）。按 Ctrl+C 停止。端口占用时可指定 --port 8001，同时修改客户端地址。
小练习：为什么不能通过直接 python main.py 就一定启动服务器？因为文件只定义应用，没有启动 Uvicorn 的执行逻辑。

### 3.6 装饰器 @ 的原理
~~~python
def decorate(func):
    print("注册函数：", func.__name__)
    return func

@decorate
def hello():
    print("Hello")

hello()
~~~
func 是函数对象，__name__ 是其名称；decorate 返回函数本身。运行输出“注册函数： hello”，再输出“Hello”。@decorate 等价于 hello = decorate(hello)。@app.get("/health") 则是 app.get("/health") 先返回装饰器，再应用到 health 函数上。注册发生在加载模块时，业务处理函数通常收到对应 HTTP 请求才执行。
小练习：删掉 hello()，还会输出注册信息吗？会，因为定义装饰函数时执行装饰器，但不会输出业务 Hello。

### 3.7 什么是路由？
路由把请求方法和路径映射到处理函数。
~~~python
@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/models")
def models():
    return {"models": ["mock-model"]}
~~~
同一路径可以同时有 GET 和 POST，对应不同处理函数。例如 GET /documents 查询文档；POST /documents 创建文档。若路径冲突，声明顺序可能影响匹配，固定路由与动态路由需要避免冲突。

### 3.8 路径参数 Path Parameter
~~~python
@app.get("/documents/{doc_id}")
def get_document(doc_id: int):
    return {"document_id": doc_id}
~~~
花括号中的 doc_id 代表可变路径段，函数同名参数接收并解析值。访问 /documents/123 返回 {"document_id":123}；/documents/abc 无法解析为整数，默认返回422。参数名要与路由占位符对应。
类型注解在这里由 FastAPI 用于解析和校验输入，而 Python 语言普通函数不会凭类型注解自动拒绝错误参数。

### 3.9 查询参数 Query Parameter
~~~python
@app.get("/search")
def search(query: str, top_k: int = 3):
    return {"query": query, "top_k": top_k}
~~~
访问 /search?query=Python&top_k=5，返回 query=Python 与 top_k=5。访问 /search?query=Python 时采用默认值3；缺少必填 query 返回422。路径中不存在、且为常见标量类型的参数通常识别为查询参数。

### 3.10 Query 约束
~~~python
from fastapi import FastAPI, Query
app = FastAPI()

@app.get("/search")
def search(query: str = Query(min_length=1, max_length=200),
           top_k: int = Query(default=3, ge=1, le=10)):
    return {"query": query, "top_k": top_k}
~~~
Query 声明查询参数规则：min_length 最小字符串长度，max_length 最大长度，ge/le 分别为大于等于/小于等于，default 是默认值。query=空字符串、top_k=0 或 11 返回422；top_k=10 正常。纯空格需要额外去空白。查询字符串本来是文本，因此允许解析有效的数字字符串；不要把它与严格 JSON 整数约束混淆。
练习：如果要限制 top_k 最多5，把 le 改为5，并验证1、5、6。

### 3.11 请求体和 Pydantic
~~~python
from pydantic import BaseModel, Field

class SearchRequest(BaseModel):
    query: str = Field(min_length=1)
    top_k: int = Field(default=3, ge=1, le=10)

@app.post("/search")
def search(request: SearchRequest):
    return request.model_dump()
~~~
BaseModel 的子类作为函数参数，FastAPI 通常从 JSON 请求体解析数据并构造模型。model_dump() 将模型转为 Python 字典。合法请求 {"query":"平面度","top_k":2} 成功，非法类型或越界参数默认返回422。用 ConfigDict(strict=True, extra="forbid", str_strip_whitespace=True) 可明确严格性、拒绝多余字段及去空白。
POST JSON 测试可在 /docs 中点击 Try it out 输入示例；也可用 curl 或 Qt post。不要把用户发送的请求字段直接当作可信身份。

### 3.12 响应模型与异常
~~~python
from fastapi import HTTPException

class SearchResponse(BaseModel):
    query: str
    count: int

@app.get("/example", response_model=SearchResponse)
def example(query: str):
    if not query.strip():
        raise HTTPException(status_code=422, detail="query must not be blank")
    return {"query": query, "count": 0}
~~~
response_model 声明返回数据契约，框架据此校验、序列化和生成文档，并按声明字段处理输出。返回数据与契约不一致是开发者需排查的服务端问题。HTTPException 用于显式返回受控错误；raise 抛出异常，终止当前处理函数。找不到文档返回404，空检索列表仍可返回200。响应模型不是权限控制。
### 3.13 自动接口文档和测试
浏览器打开 /docs，选择 GET 或 POST 接口、Try it out、填参数、Execute。观察 Request URL、响应状态和正文；/openapi.json 描述 API 参数与模型，有助于 Qt 客户端联调。测试可用 TestClient(app)，在进程内调用，不需要启动 Uvicorn；真实网络层仍需另做集成测试。
## 4. AI 实际用途
FastAPI 常被用来将检索、模型推理、工具调用封装为统一 API。当前项目只模拟关键词搜索，未来可将 service 层换成向量检索或 Ollama 客户端，而维持相对稳定的接口契约。模型推理的超时、流式响应、取消、并发控制等后续系统学习；今天不要把模型执行混在路由函数里。

## 5. C++/Qt 对照
| 概念 | FastAPI/Python | C++/Qt |
|---|---|---|
| 入口 | @app.get/post | 自定义网络服务处理函数 |
| 请求结构 | Pydantic BaseModel | C++结构体、QJsonObject、显式验证 |
| JSON 序列化 | FastAPI/Pydantic | QJsonDocument |
| 接口调用 | TestClient/httpx | QNetworkAccessManager |
Qt 界面持续使用信号槽处理异步响应，Python 后端负责业务处理；协议接口层让两端解耦。

## 6. 进阶选学
def 与 async def：同步路由可运行在线程池，异步路由适合可 await 的非阻塞 I/O。async 不会自动让 CPU 密集任务快起来；不要在 async 函数直接执行耗时阻塞代码。后续学习 APIRouter、依赖注入、异常处理、日志、鉴权、数据库和流式响应。
## 7. 独立项目：模拟企业知识库 FastAPI 服务
项目采用分层目录：
- [schemas.py](../07-完整项目源码/Day08/schemas.py)：请求/响应数据契约。
- [service.py](../07-完整项目源码/Day08/service.py)：检索与查询逻辑，模拟数据。
- [main.py](../07-完整项目源码/Day08/main.py)：应用、路由、参数和错误响应。
- [test_main.py](../07-完整项目源码/Day08/test_main.py)：8组自动化测试。
- [requirements.txt](../07-完整项目源码/Day08/requirements.txt)：依赖。

### schemas.py
~~~python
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
~~~

### service.py
~~~python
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
~~~

### main.py
~~~python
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
~~~

### test_main.py
~~~python
import unittest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

class TestAPI(unittest.TestCase):
    def test_root(self):
        self.assertEqual(client.get("/").json(), {"message": "Hello FastAPI"})

    def test_health(self):
        self.assertEqual(client.get("/health").status_code, 200)

    def test_document(self):
        res = client.get("/documents/1")
        self.assertEqual((res.status_code, res.json()["id"]), (200, 1))

    def test_missing_document(self):
        self.assertEqual(client.get("/documents/999").status_code, 404)

    def test_invalid_path(self):
        self.assertEqual(client.get("/documents/abc").status_code, 422)

    def test_query_search(self):
        res = client.get("/search", params={"query": "平面度", "top_k": 1})
        self.assertEqual((res.status_code, res.json()["count"]), (200, 1))

    def test_body_search(self):
        res = client.post("/search", json={"query": "平面度", "top_k": 2})
        self.assertEqual((res.status_code, res.json()["count"]), (200, 2))

    def test_invalid_requests(self):
        for url in ["/search", "/search?query=A&top_k=0", "/search?query=%20"]:
            with self.subTest(url=url):
                self.assertEqual(client.get(url).status_code, 422)
        for data in [{"query": " "}, {"query": "A", "top_k": 11},
                     {"query": "A", "top_k": "2"}, {"query":"A","admin":True}, {}]:
            with self.subTest(data=data):
                self.assertEqual(client.post("/search", json=data).status_code, 422)

if __name__ == "__main__":
    unittest.main()
~~~

### requirements.txt
~~~text
fastapi>=0.115,<1
uvicorn>=0.30,<1
httpx>=0.27,<1
pydantic>=2,<3
~~~

### 运行与测试
Windows PowerShell：进入 Day08 目录。
~~~powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn main:app --reload
~~~
Linux 使用 .venv/bin/python 替换解释器。打开浏览器 http://127.0.0.1:8000/docs，或用另一个终端的 PowerShell：
~~~powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8000/health"
Invoke-RestMethod -Uri "http://127.0.0.1:8000/documents/1"
$body = @{query="平面度"; top_k=1} | ConvertTo-Json
Invoke-RestMethod -Uri "http://127.0.0.1:8000/search" -Method Post -ContentType "application/json" -Body ([System.Text.Encoding]::UTF8.GetBytes($body))
~~~
预期状态：/health 200；/documents/1 返回模拟文档；/documents/999 404；POST /search 中 top_k=1 返回1条记录、top_k=0 返回422。
测试：在 Day08 目录使用 .\.venv\Scripts\python.exe -m unittest -v（Linux 使用对应解释器）。本次重建版本已在测试环境运行8项测试方法并全部通过。当前项目仅供学习，不直接暴露到公网，不包含真正的权限过滤；后续再接入企业项目。
关键步骤：请求先被 Uvicorn 接收 → FastAPI 路由匹配 → Pydantic/Query 解析校验 → service 检索 → response_model 序列化 → HTTP 响应。schemas、service、main 分离可减少耦合，service 可进行独立单元测试；OpenAPI 会描述模型和路由。

## 8. 分层练习及详细答案
1. 基础：启动 server:api 中 server 和 api 分别是什么？答：模块与应用对象名，不是任意关键字。
2. 基础：@app.get("/health") 会立即执行 health 吗？答：装饰器注册函数，业务函数通常请求到来才执行。
3. 提高：/documents/abc 和 /documents/999 有什么区别？答：前者整数校验失败422；后者整数合法但没有对应文档，404。
4. 提高：为什么 GET 的 top_k=2 可以从字符串解析整数，而 POST JSON 中 "2" 被拒绝？答：URL 参数天生是文本，Query 会解析；JSON 模型开启严格模式，要求 JSON 数值而非字符串。
5. 工程：如何给接口增加字段限制？答：在 Query 或 Field 设置范围、长度，通过边界和无效输入测试。
6. 挑战：检索接口如何避免越权？答：从可信认证获取身份，对数据做授权过滤，最少化响应，仅结构校验不够，并测试不同权限上下文。

## 9. 常见错误
- ModuleNotFoundError：确认 VS Code 使用 venv 对应解释器，检查 python -m pip show。
- Error loading ASGI app：确认当前目录、文件名、app 对象名、import 与语法错误。
- Address already in use：切换端口，客户端地址也要改。
- 404：路径错误或资源不存在；看 /docs 和 detail。
- 422：查看参数位置、类型、规则；不要把含敏感输入的完整错误日志公开。
- 服务能从本机访问、局域网其他机器不能：默认回环地址；实际开放服务需要受控地址、防火墙、认证等措施。

## 10. 场景面试
[[Day08-面试题]] 共12道模拟社招题。

## 11. 官方资源
- https://fastapi.tiangolo.com/tutorial/
- https://fastapi.tiangolo.com/tutorial/path-params/
- https://fastapi.tiangolo.com/tutorial/query-params/
- https://fastapi.tiangolo.com/tutorial/body/
- https://fastapi.tiangolo.com/tutorial/testing/
- https://www.uvicorn.org/

## 12. 总结与验收
- [ ] 区分 FastAPI、Uvicorn、ASGI 和 Pydantic
- [ ] 能独立启动并打开 /docs
- [ ] 能区分路径、查询及 JSON 请求体参数
- [ ] 理解装饰器、响应模型与 HTTPException
- [ ] 运行独立项目并执行8项测试
- [ ] 能回答至少6道专业面试题
