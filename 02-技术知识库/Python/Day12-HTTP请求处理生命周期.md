---
date: 2026-12-25
day: 12
tags: [Python, FastAPI, HTTP, Pydantic, 工业检测, 复盘]
---
# HTTP 请求处理生命周期
[[学习首页]] · [[Day11课程索引]] · [[Day12课程索引]] · [[Day12-FastAPI请求与响应全流程复盘]] · [[Day12-HTTP请求处理生命周期]] · [[Day12-数据校验与业务判定]] · [[Day12-面试题]]

## 请求到响应的完整顺序

1. Qt 客户端构造 HTTP POST /measurements，JSON body 指定 device_id/value。
2. Uvicorn 接收 HTTP，并将请求交给 ASGI 应用。
3. FastAPI 匹配方法和路由，根据 Measurement 模型解析请求体。
4. Pydantic 检查字段及范围；无效请求产生 422，不进入路由业务逻辑。
5. 调用 is_qualified，得到业务布尔值。
6. FastAPI 将返回字典序列化为 JSON 与 HTTP 状态码，Qt 解析。

## 四、基础知识体系总结

| 术语 | 通俗解释 | 对应代码或工具 |
|--------|--------|--------|
| Client | 发起请求的一方 | Qt 客户端 |
| Server | 接收请求并提供服务的一方 | Python 后端 |
| HTTP | 客户端与服务器之间的通信协议 | GET、POST |
| API | 软件对外提供的调用接口 | `/measurements` |
| JSON | 结构化数据交换格式 | QJsonObject |
| Route | 请求路径与处理函数的映射 | `@app.post()` |
| Schema | 数据结构及约束描述 | BaseModel |
| Validation | 检查输入是否合法 | Field |
| Business Logic | 实现具体业务规则 | is\_qualified |
| Serialization | 将对象转换为可传输的数据 | JSON 响应 |
| Uvicorn | 运行 ASGI 应用的服务器 | uvicorn |
| Swagger UI | 可视化接口调试页面 | `/docs` |


## 八、C++/Qt 与 Python 后端技术对照

| 功能 | C++/Qt | Python 后端 |
|--------|--------|--------|
| HTTP 请求 | QNetworkAccessManager | requests / httpx |
| JSON 对象 | QJsonObject | dict |
| JSON 数组 | QJsonArray | list |
| 数据结构 | struct / class | BaseModel |
| 参数校验 | 手动判断 | Pydantic |
| 业务函数 | 普通 C++ 函数 | def |
| 异常处理 | try / catch | try / except |
| 单元测试 | Qt Test | pytest |
| HTTP 服务 | Qt 网络服务或第三方框架 | FastAPI + Uvicorn |

未来不需要为了转 AI 而完全放弃 Qt。可以保留成熟的桌面客户端，将大模型调用、知识库检索和 AI 工作流放在 Python 后端。


