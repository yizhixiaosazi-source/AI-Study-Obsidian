---
date: 2026-12-27
day: 14
tags: [Python, FastAPI, Pydantic, 模块化, 阶段复盘]
---
# Day14｜FastAPI 服务封装与第一阶段复盘

2026年12月27日 · 星期日

第一阶段：Python 与 FastAPI

**Day14 / 90**

课程推送进度15.6%，不代表实际学习完成率。

> 根据当天已推送课程补归档，原五个源码文件与测试保持不变；不可读取的交互自评和面试题另行标注新编。仅用模拟数据，本地同步未核实。

## 一、今日必做任务（75分钟）

今天是 Python 与 FastAPI 第一阶段的最后一天。目标是完成一个具有独立数据模型、业务逻辑、HTTP 接口和自动化测试的小型工业检测服务。

## 周日实操计划

75分钟

- [ ] 创建项目目录（10分钟）
- [ ] 理解请求和响应模型（15分钟）
- [ ] 运行独立业务函数（10分钟）
- [ ] 启动服务（10分钟）
- [ ] 手动提交合格/不合格样例（15分钟）
- [ ] 自动化测试与阶段复盘（15分钟）

**忙碌版（20分钟）：** 直接复制下面的源码，启动服务，分别提交10.02和10.08两个模拟检测值，验证返回结果。

不要求补做前13天的练习，今天的项目可以独立运行。

## 二、今天新增的知识点

前几天我们已经接触了请求模型，今天增加一个重要概念：**响应模型（Response Model）**。

绿色部分为今日新增知识点。

### 2.1 请求模型与响应模型

| 对比项 | 请求模型 | 响应模型 |
|--------|--------|--------|
| 英文 | Request Model | Response Model |
| 作用 | 定义客户端传入的数据 | 定义服务端返回的数据 |
| 校验对象 | 外部输入 | 接口输出 |
| 今日类名 | Measurement | MeasurementResult |
| C++ 类比 | 请求结构体 | 响应结构体 |

例如，Qt 客户端只需要传入设备编号和检测值，而服务端需要返回检测值、合格状态以及公差范围。

输入与输出并不一定具有相同的数据结构，因此应该分别定义。

### 2.2 response\_model 参数

```python
@app.post(
    "/measurements",
    response_model=MeasurementResult
)
```

这段代码告诉 FastAPI：

接口返回的数据应符合 `MeasurementResult` 定义的结构。

它还能够帮助完成输出校验、序列化、字段过滤和接口文档生成。

这对于以后开发 RAG、Agent 和本地模型接口非常重要，因为 Qt 客户端需要稳定的响应格式，而不能每次都猜测后端返回了什么字段。

## 三、完整实操项目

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

### 3.2 schemas.py：数据模型

```python
from typing import Literal

from pydantic import BaseModel, Field

class Measurement(BaseModel):
    """检测请求模型。"""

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

class MeasurementResult(BaseModel):
    """检测响应模型。"""

    device_id: str
    value: float
    unit: str
    lower: float
    upper: float
    qualified: bool
    result: str
```

这里定义了两个类：

`Measurement` 用来约束客户端输入；`MeasurementResult` 用来约束后端输出。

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

## 四、启动与验证服务

在项目目录打开终端。

Windows：

```bash
python -m pip install -r requirements.txt
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

银河麒麟 Linux：

```bash
python3 -m pip install -r requirements.txt
python3 -m uvicorn main:app --host 127.0.0.1 --port 8000
```

公司离线环境需要使用提前准备并审核过的离线依赖包。

浏览器访问：[http\://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

### 样例一：合格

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

### 样例二：不合格

将 `value` 修改为 `10.08`，预期仍然返回 HTTP 200，但 `qualified` 为 `false`。

### 静态模拟

10.02 和 10.08 都为 HTTP 200，分别返回合格和不合格。只使用合成示例，未连接真实设备。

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

## 六、周日阶段复盘

第一阶段结束后，你需要逐步建立以下知识体系。不要求今天全部掌握。

## 第一阶段掌握程度自评（新编替代）

原交互自评不可读取。自行标记掌握/需复习/未评估：Python 函数和模块、HTTP 请求与 JSON、FastAPI 路由、Pydantic 请求校验、业务规则、响应模型、自动化测试。没有真实学习反馈不自行标记。

## 七、90天转岗路线总览

明天开始进入你转岗路线中更贴近实际 AI 开发的部分。

## 八、下周学习安排

| 日期 | 课程 | 必做时间 |
|--------|--------|--------|
| 12月28日 | Day15：Ollama 本地对话 API | 40分钟 |
| 12月29日 | Day16：Python HTTP 请求及超时处理 | 40分钟 |
| 12月30日 | Day17：Qt 非流式模型调用 | 40分钟 |
| 12月31日 | Day18：流式响应与缓冲区处理 | 40分钟 |
| 1月1日 | Day19：请求失败排查复习 | 10分钟 |
| 1月2日 | Day20：Qt 流式输出与中文显示 | 75分钟 |
| 1月3日 | Day21：Qt 本地 AI 问答原型 | 75分钟 |

第二阶段会结合 Qt 5.15.2、C++11、qmake、QNetworkAccessManager 和 Ollama 展开，不要求你放弃原有的 C++ 技术栈。

## 九、归档

[[学习首页]] · [[Day13课程索引]] · [[Day14课程索引]] · [[Day14-FastAPI服务封装与阶段复盘]] · [[Day14-请求模型与响应模型]] · [[Day14-Python后端模块化]] · [[Day14-面试题]]

上一课：[[Day13-FastAPI接口联调与自动化测试]]；下节：Day15 Ollama 本地对话 API。见独立索引、源码、技术笔记和补编面试题。未来的本地模型练习可以使用已安装的 Ollama 模型标签及合成提示词，不上传公司资料。

**今日核心目标：能够独立运行一个具有输入校验、业务判定和规范输出的 Python 后端服务。**

今天最多学习75分钟，不额外补课，22:10后不再安排 AI 学习。
