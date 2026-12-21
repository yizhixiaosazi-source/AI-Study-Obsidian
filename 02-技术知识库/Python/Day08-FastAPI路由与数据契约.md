---
date: 2026-12-21
day: 8
tags: [FastAPI, REST, Pydantic, 知识点]
---
# Day08 FastAPI 路由与数据契约
[[Day08-FastAPI从零入门]] · [[Day07-HTTP请求响应与REST契约]] · [[Day08-面试题]] · [[学习首页]]
## 组件职责
Uvicorn 是 ASGI 服务器，ASGI 是服务器与应用间的规范，FastAPI 管路由等功能，Pydantic 管数据契约；业务检索与模型调用放在独立 service 层。
## 参数判断
| 声明 | 来源 |
|---|---|
| @app.get("/documents/{doc_id}") 中 doc_id:int | 路径 |
| def search(query:str, top_k:int=3) | 查询 |
| Query(default=3,ge=1,le=10) | 带规则的查询参数 |
| def search(request:SearchRequest) | Pydantic 请求体模型 |
| response_model=SearchResponse | 对响应数据进行模型约束 |
参数类型注解不等于 Python 自动验证；“FastAPI 自动校验”来自框架对注解的使用。请求体模型可用 ConfigDict 控制严格模式和额外字段处理。
## 最小代码与启动
~~~python
from fastapi import FastAPI
app = FastAPI()

@app.get("/health")
def health():
    return {"status":"ok"}
~~~
main.py 中的 app 通过 python -m uvicorn main:app --reload 启动。localhost:8000/docs 是默认交互文档。--reload 是开发模式。
## 典型错误
- 404：找不到路径或业务资源。
- 422：参数或 JSON 内容不能按契约处理。
- ASGI app 加载失败：模块、应用变量、当前目录、依赖和 import。
- 响应验证失败：服务函数返回结构与 response_model 不匹配，需修复服务端。
## 测试策略
用 TestClient(app) 在进程内测试正常响应、错误分支和边界；用真实 HTTP 请求另测地址、端口、防火墙、反向代理。单独测试 service 时不需要启动服务器。
## 与 AI 应用关联
将 HTTP 路由、数据模型、检索和推理分层；API 可能保持稳定而内部模型可替换。异步仅在恰当的非阻塞 I/O 等场景有优势，不自动加速计算。企业应用必须验证身份和文档权限、日志脱敏、资源限制。
## 验收
- [ ] 能解释 Uvicorn 与 FastAPI 并非同一层
- [ ] 区分三种参数来源
- [ ] 能用 TestClient 复现422和404
- [ ] 能描述响应模型与业务授权的区别
