---
date: 2026-12-26
day: 13
tags: [Python, FastAPI, TestClient, Pytest, 工业检测]
---
# TestClient 接口测试
[[学习首页]] · [[Day12课程索引]] · [[Day13课程索引]] · [[Day13-FastAPI接口联调与自动化测试]] · [[Day13-TestClient接口测试]] · [[Day13-Pytest参数化测试]] · [[Day13-面试题]]

TestClient 直接调用 ASGI 应用，无须启动网络服务。手动 Swagger 调试和自动化接口回归应互补。

## 四、接口测试实操

### 测试一：正常合格数据

请求：

```json
{
    "device_id": "DEV001",
    "value": 10.02,
    "unit": "mm"
}
```

预期响应：

```json
{
    "device_id": "DEV001",
    "value": 10.02,
    "unit": "mm",
    "lower": 9.95,
    "upper": 10.05,
    "qualified": true,
    "result": "合格"
}
```

### 测试二：合法但不合格的数据

将 `value` 修改为 `10.08`。

预期返回 HTTP 200，且 `qualified` 为 `false`。

### 测试三：非法数据

将 `value` 修改为 `120`。

预期返回 HTTP 422，业务函数不执行。


### 核心语法解释

| 代码 | 含义 |
|--------|--------|
| `TestClient(app)` | 创建用于测试 ASGI 应用的客户端 |
| `client.post()` | 模拟发送 POST 请求 |
| `json=` | 将 Python 数据作为 JSON 请求体发送 |
| `response.status_code` | 获取 HTTP 状态码 |
| `response.json()` | 将 JSON 响应解析为 Python 对象 |
| `assert` | 断言实际结果是否符合预期 |
| `parametrize` | 使用多组参数重复执行测试 |
| `pytest -v` | 显示详细测试结果 |

`TestClient` 不需要提前启动 Uvicorn 服务。它适合测试应用内部的接口处理流程，但不能完全代替实际网络环境下的联调测试。


