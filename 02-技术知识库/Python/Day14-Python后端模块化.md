---
date: 2026-12-27
day: 14
tags: [Python, FastAPI, Pydantic, 模块化, 阶段复盘]
---
# Python 后端模块化
[[学习首页]] · [[Day13课程索引]] · [[Day14课程索引]] · [[Day14-FastAPI服务封装与阶段复盘]] · [[Day14-请求模型与响应模型]] · [[Day14-Python后端模块化]] · [[Day14-面试题]]

### 3.1 项目目录

```text
Day14/
├── main.py
├── schemas.py
├── measurement.py
├── test_main.py
└── requirements.txt
```

今天将数据模型从 `main.py` 中独立出来，目的是理解各模块的职责，而不是为了增加项目复杂度。


### 3.3 measurement.py：业务逻辑

```python
def is_qualified(
    value: float,
    lower: float,
    upper: float
) -> bool:
    """判断检测值是否在合格范围内。"""

    if lower > upper:
        raise ValueError("下限不能大于上限")

    return lower <= value <= upper
```

继续使用之前的独立业务函数，不重复编写判定逻辑。

### 3.4 main.py：服务入口

```python
from fastapi import FastAPI

from schemas import Measurement, MeasurementResult
from measurement import is_qualified

app = FastAPI(
    title="工业检测服务",
    version="1.0.0"
)

@app.post(
    "/measurements",
    response_model=MeasurementResult
)
def receive_measurement(data: Measurement):

    lower = 9.95
    upper = 10.05

    qualified = is_qualified(
        data.value,
        lower,
        upper
    )

    return MeasurementResult(
        device_id=data.device_id,
        value=data.value,
        unit=data.unit,
        lower=lower,
        upper=upper,
        qualified=qualified,
        result="合格" if qualified else "不合格"
    )
```

### 3.5 requirements.txt：依赖管理

```text
fastapi>=0.115,<1
pydantic>=2,<3
uvicorn>=0.30,<1
httpx>=0.27,<1
pytest>=8,<10
```

这些是教学项目的依赖范围，不是已经验证过的精确版本锁定文件。


## 五、自动化测试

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
        (10.02, True),
        (10.05, True),
        (10.08, False)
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

    result = response.json()

    assert result["qualified"] == expected
    assert result["value"] == value
    assert result["result"] == (
        "合格" if expected else "不合格"
    )

@pytest.mark.parametrize(
    "value",
    [-1, 101, "abc"]
)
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

执行测试：

```bash
python -m pytest -v
```

预期结果：

```text
9 passed
```

补归档验证：用 TestClient 直接执行原 9 组等价 HTTP 断言，检查状态码、qualified、value、result，全部通过；环境没有 pytest，未执行 pytest 命令。

---


