---
date: 2026-12-27
day: 14
tags: [Python, FastAPI, Pydantic, 模块化, 阶段复盘]
---
# 请求模型与响应模型
[[学习首页]] · [[Day13课程索引]] · [[Day14课程索引]] · [[Day14-FastAPI服务封装与阶段复盘]] · [[Day14-请求模型与响应模型]] · [[Day14-Python后端模块化]] · [[Day14-面试题]]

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


实际开发应区别输出校验与输入校验；响应字段过滤不能替代授权策略。
