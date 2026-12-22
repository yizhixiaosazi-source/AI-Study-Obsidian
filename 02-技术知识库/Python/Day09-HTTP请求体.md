---
date: 2026-12-22
day: 9
tags: [HTTP, REST, FastAPI]
---
# Day09 HTTP 请求体
[[学习首页]] · [[Day09-FastAPI请求体与POST请求]] · [[Day09-Pydantic数据模型]] · [[Day08-FastAPI路由与数据契约]]
- 路径参数定位资源；查询参数用于筛选；请求体承载复杂业务数据。
- Content-Type 表明正文媒体类型；Accept 表明希望接收的类型。
- JSON 对象需要正确序列化、编码；Qt 的 QJsonDocument::toJson 返回 QByteArray。
- POST 不天然保密或幂等；实际创建和慢任务要设计授权、重试和去重。
- FastAPI 路由参数为 BaseModel 时通常从 JSON 请求体读取；无法满足结构契约时默认422。
- 今日接口只回显模拟数据，返回200，只表示处理成功，并非业务合格判定。
~~~http
POST /measurements HTTP/1.1
Content-Type: application/json

{"device_id":"DEV001","value":10.02,"unit":"mm"}
~~~
以上为简化示意，省略实际传输头字段。/docs 可以交互调试，/openapi.json 描述机器可读契约。
