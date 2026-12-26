---
date: 2026-12-26
day: 13
tags: [Python, FastAPI, TestClient, Pytest, 工业检测]
---
# Pytest 参数化测试
[[学习首页]] · [[Day12课程索引]] · [[Day13课程索引]] · [[Day13-FastAPI接口联调与自动化测试]] · [[Day13-TestClient接口测试]] · [[Day13-Pytest参数化测试]] · [[Day13-面试题]]

## 五、自动化测试

之前使用 Swagger 是手动测试，每次都需要自己输入数据。今天使用 pytest 将测试过程自动化。

### test\_main.py

```python
import pytest
from fastapi.testclient import TestClient

from main import app

client = TestClient(app)

@pytest.mark.parametrize(
    "value, expected",
    [
        (9.94, False),
        (9.95, True),
        (10.00, True),
        (10.05, True),
        (10.06, False)
    ]
)
def test_qualification(value, expected):

    response = client.post(
        "/measurements",
        json={
            "device_id": "DEV001",
            "value": value
        }
    )

    assert response.status_code == 200
    assert response.json()["qualified"] == expected

@pytest.mark.parametrize("value", [-1, 101, "abc"])
def test_invalid_value(value):

    response = client.post(
        "/measurements",
        json={
            "device_id": "DEV001",
            "value": value
        }
    )

    assert response.status_code == 422

def test_invalid_unit():

    response = client.post(
        "/measurements",
        json={
            "device_id": "DEV001",
            "value": 10.02,
            "unit": "cm"
        }
    )

    assert response.status_code == 422
```

运行：

```bash
python -m pytest -v
```

预期结果为 `9 passed`。补归档核验：原 9 组参数化 HTTP 测试数据通过等价的 TestClient 直接断言；环境没有 pytest，因此未执行 pytest 命令。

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



边界值、量程越界、非法文本和不支持的单位是不同用例。测试失败先定位状态码或 JSON 结构，再检查校验与业务逻辑。
