---
date: 2026-12-25
day: 12
tags: [Python, FastAPI, HTTP, Pydantic, 工业检测, 复盘]
---
# 数据校验与业务判定
[[学习首页]] · [[Day11课程索引]] · [[Day12课程索引]] · [[Day12-FastAPI请求与响应全流程复盘]] · [[Day12-HTTP请求处理生命周期]] · [[Day12-数据校验与业务判定]] · [[Day12-面试题]]

| 测量值 | 输入校验 | 合格判定 | HTTP |
|---|---|---|---|
| -1、101 | 失败 | 不执行 | 422 |
| 9.94、10.06 | 通过 | false | 200 |
| 9.95、10.00、10.05 | 通过 | true | 200 |

数据校验：设备量程 0～100 mm；业务判定：闭区间 9.95～10.05 mm。实际精密计量应采用明确的规格、修约与不确定度要求；本例固定公差，不代表实际项目。

```python
def is_qualified(
    value: float,
    lower: float,
    upper: float
) -> bool:
    return lower <= value <= upper
```

## 七、自动化测试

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
def test_measurement(value, expected):

    response = client.post(
        "/measurements",
        json={
            "device_id": "DEV001",
            "value": value
        }
    )

    assert response.status_code == 200
    assert response.json()["qualified"] == expected

@pytest.mark.parametrize("value", [-1, 101])
def test_invalid_value(value):

    response = client.post(
        "/measurements",
        json={
            "device_id": "DEV001",
            "value": value
        }
    )

    assert response.status_code == 422
```

运行：

```bash
python -m pytest -q
```

预期结果为 `7 passed`。补归档验证：在 FastAPI TestClient 中执行了与原 7 组参数化测试等价的 HTTP 请求与断言，全部通过；当前环境无 pytest，因此未运行 pytest 命令。


