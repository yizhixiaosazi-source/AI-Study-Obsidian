---
date: 2026-12-26
day: 13
tags: [Python, FastAPI, TestClient, Pytest, 工业检测]
---
# Day13｜FastAPI 工业检测接口联调与自动化测试

2026年12月26日 · 星期六

第一阶段：Python 与 FastAPI

**Day13 / 90**

课程推送进度14.4%，不代表实际学习完成率。

> 根据原课程补归档；保留原源码与测试，新编自测及面试题另行标注。仅使用模拟数据，本地 Obsidian 同步未核实。

## 一、今日必做任务（75分钟）

今天不学习新框架，而是把前几天学习的 POST、Pydantic、Python 函数和自动化测试串联起来，完成一个小型工业检测后端。

## 周六实操清单

75分钟

- [ ] 建立项目目录（10分钟）
- [ ] 阅读业务函数（10分钟）
- [ ] 阅读接口及模型（15分钟）
- [ ] 启动服务（10分钟）
- [ ] Swagger 手动测试（15分钟）
- [ ] 执行自动化测试与复盘（15分钟）

**忙碌版（20分钟）：** 直接复制今日源码，启动 FastAPI，在 Swagger 中分别提交10.02、10.08和120三个模拟检测值，观察返回结果即可。

今日源码不依赖你已经完成前几天的练习。

## 二、今日项目目标

模拟一个工业测量软件，设备量程为0～100 mm，产品标准尺寸为10 mm，允许偏差为±0.05 mm。

验收标准：

| 输入检测值 | HTTP 状态码 | 业务结果 |
|--------|--------|--------|
| 10.02 | 200 | 合格 |
| 10.08 | 200 | 不合格 |
| 9.95 | 200 | 合格 |
| 10.05 | 200 | 合格 |
| \-1 | 422 | 不执行判定 |
| 120 | 422 | 不执行判定 |

## 三、完整实操源码

### 3.1 创建项目目录

```text
Day13/
├── main.py
├── measurement.py
├── test_main.py
└── requirements.txt
```

### 3.2 measurement.py：业务逻辑层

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

这个模块不依赖 FastAPI，可以独立调用和测试。

### 3.3 main.py：数据模型与接口层

```python
from typing import Literal

from fastapi import FastAPI
from pydantic import BaseModel, Field

from measurement import is_qualified

app = FastAPI(title="工业检测判定服务")

class Measurement(BaseModel):
    device_id: str = Field(
        min_length=1,
        max_length=20
    )

    value: float = Field(
        ge=0,
        le=100,
        allow_inf_nan=False
    )

    unit: Literal["mm"] = "mm"

@app.post("/measurements")
def receive_measurement(data: Measurement):

    lower = 9.95
    upper = 10.05

    qualified = is_qualified(
        data.value,
        lower,
        upper
    )

    return {
        "device_id": data.device_id,
        "value": data.value,
        "unit": data.unit,
        "lower": lower,
        "upper": upper,
        "qualified": qualified,
        "result": "合格" if qualified else "不合格"
    }
```

今天新增的 `Literal["mm"]` 表示该字段只允许指定的字面值 `mm`，在这里比使用正则表达式更简单。

### 3.4 requirements.txt：项目依赖

```text
fastapi>=0.115,<1
pydantic>=2,<3
uvicorn>=0.30,<1
httpx>=0.27,<1
pytest>=8,<10
```

在项目目录执行：

```bash
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload
```

银河麒麟 Linux 可根据环境将 `python` 替换为 `python3`。企业离线环境应通过预先准备好的离线依赖包安装，不直接连接公网。

打开浏览器：

[http\://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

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

### 接口模拟（静态）

分别发送 10.02、10.08、120，比较 200/合格、200/不合格、422/未执行判定。仅教学模拟。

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

## 六、C++/Qt 经验迁移

| 测试功能 | C++/Qt | Python |
|--------|--------|--------|
| 测试框架 | Qt Test | pytest |
| 结果比较 | QCOMPARE | assert |
| 条件验证 | QVERIFY | assert |
| 数据驱动测试 | QTest::newRow | parametrize |
| JSON 解析 | QJsonDocument | response.json() |
| HTTP 请求 | QNetworkAccessManager | httpx |

未来开发企业 RAG 知识库，也可以采用类似的自动化测试方式，验证检索结果、模型响应结构、权限控制和异常处理。

## 七、今日知识自测

> 原交互自测未能读取，以下为新编复习题。

1. 为何 10.08 返回 200？合法但不合格。
2. 为何 120 返回 422？超量程，在数据校验层拒绝。
3. Literal["mm"] 有何作用？只允许单位 mm。
4. TestClient 需要 Uvicorn 启动吗？不需要；它直接测试 ASGI 应用。
5. parametrize 如何减少重复？同一函数传入多组数据分别断言。


## 八、完整归档

[[学习首页]] · [[Day12课程索引]] · [[Day13课程索引]] · [[Day13-FastAPI接口联调与自动化测试]] · [[Day13-TestClient接口测试]] · [[Day13-Pytest参数化测试]] · [[Day13-面试题]]

上一课：[[Day12-FastAPI请求与响应全流程复盘]]；下节 Day14 服务封装与阶段复盘。完整面试场景题见 [[Day13-面试题]]。

官方参考：[FastAPI 接口测试](https://fastapi.tiangolo.com/tutorial/testing/) · [Pytest 参数化测试](https://docs.pytest.org/en/stable/how-to/parametrize.html)

## 九、后续学习安排

| 日期 | 课程 | 时间 |
|--------|--------|--------|
| 12月26日 | Day13 接口联调与测试 | 75分钟 |
| 12月27日 | Day14 服务封装与阶段复盘 | 75分钟 |
| 12月28日 | Day15 Ollama 本地模型 API | 40分钟 |
| 12月29日 | Day16 Python HTTP 请求与超时处理 | 40分钟 |
| 12月30日 | Day17 Qt 调用模型接口 | 40分钟 |

**今日核心目标：不仅要能够编写一个接口，还要能够通过测试证明它在正常、异常和边界情况下都符合预期。**

今天完成75分钟实操即可，剩余时间留给安徽省考、软考和休息。
