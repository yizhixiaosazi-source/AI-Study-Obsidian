---
date: 2026-12-23
day: 10
tags: [Python, FastAPI, Pydantic, AI]
---
# Day10｜Pydantic 数据校验与 Field 约束
[[学习首页]] · [[Day09课程索引]] · [[Day10课程索引]] · [[Day10-Pydantic数据校验与Field约束]] · [[Day10-Field字段约束]] · [[Day10-数据校验与业务规则]] · [[Day10-面试题]]

上一课：[[Day09-FastAPI请求体与POST请求]]；下一课：Day11 业务逻辑封装与检测合格判定（待生成）。

> 根据当天已推送的原课程补归档，保留原始源码和测试；未保存的交互题以明确标注的新练习补充。仅模拟数据。进度不代表已学习。

## 一、今日学习任务（40分钟）

今天继续昨天的工业检测数据接收接口，学习如何在 Python 后端限制输入参数的合法范围。

### 今晚 21:30–22:10（40分钟）

- 回顾昨天接口 5 分钟
- 理解 Field 10 分钟
- 改代码、启动服务 15 分钟
- 提交合法和非法请求并记录结果 10 分钟

**忙碌版（21:40–22:00）：** 只修改 `value` 字段，增加上下限约束，然后在 Swagger 中提交一次非法数据，观察 HTTP 422 即可。

早上地铁通勤期间只需要阅读下面的知识点，不需要编写代码。

## 二、为什么需要数据校验？

假设你的 Qt 软件需要向 Python 后端发送设备检测数据，昨天定义的模型如下：

```python
class Measurement(BaseModel):
    device_id: str
    value: float
    unit: str = "mm"
```

虽然已经限制了 `value` 的数据类型，但仍然存在问题。

| 输入 value | 昨日模型能否接收 | 是否符合模拟业务要求 |
|--------|--------|--------|
| 10.02 | 能 | 是 |
| -100 | 能 | 否 |
| 999999 | 能 | 否 |
| "abc" | 不能 | 否 |

因为 `float` 只约束数据类型，并不约束数值范围。

这就需要使用今天的核心知识点：**Field**。

## 三、基础知识精讲

### 3.1 什么是 Field？

`Field` 是 Pydantic 提供的字段配置函数，可以设置数据范围、字符串长度、默认值、字段描述等信息。

```python
from pydantic import BaseModel, Field

class Measurement(BaseModel):
    value: float = Field(ge=0, le=100)
```

这段代码表示：

- `value` 必须能够被解析为浮点数。
- `ge=0` 表示大于或等于0。
- `le=100` 表示小于或等于100。
- 没有提供默认值，因此该字段必填。

### 3.2 Field 常用参数

| 参数 | 英文含义 | 作用 |
|--------|--------|--------|
| `gt` | Greater Than | 大于 |
| `ge` | Greater or Equal | 大于等于 |
| `lt` | Less Than | 小于 |
| `le` | Less or Equal | 小于等于 |
| `min_length` | Minimum Length | 最小长度 |
| `max_length` | Maximum Length | 最大长度 |
| `pattern` | Pattern | 正则表达式约束 |
| `default` | Default | 默认值 |
| `description` | Description | 字段说明 |
| `strict` | Strict | 严格类型校验 |
| `multiple_of` | Multiple Of | 倍数约束 |

**数轴理解：** ge/le 包含边界（实心圆），gt/lt 排除边界（空心圆）。

### 3.3 与 C++/Qt 的区别

如果使用 C++，通常需要手动编写判断逻辑：

```cpp
bool isValid(double value)
{
    return value >= 0.0 && value <= 100.0;
}
```

而使用 Pydantic：

```python
value: float = Field(ge=0, le=100)
```

这属于**声明式校验（Declarative Validation）**。

你只需要声明数据应该满足什么条件，框架就会负责执行相应的校验。

此外，FastAPI 还能根据这些约束自动生成 OpenAPI 接口文档。

### 3.4 数据校验不等于业务判定

这是今天最重要的工程知识点。

假设模拟设备量程为0～100 mm，产品合格范围为9.95～10.05 mm。

| 检测值 | 数据是否合法 | 产品是否合格 |
|--------|--------|--------|
| -1 mm | 否 | 不执行判定 |
| 9.90 mm | 是 | 不合格 |
| 10.02 mm | 是 | 合格 |
| 10.08 mm | 是 | 不合格 |
| 101 mm | 否 | 不执行判定 |

今天只实现数据合法性校验，明天再实现产品合格判定。

## 四、今日项目：工业检测数据校验接口

### 4.1 完整源码 main.py

```python
from fastapi import FastAPI
from pydantic import BaseModel, Field

# 创建 FastAPI 应用
app = FastAPI(title="工业检测数据校验接口")

# 定义检测数据模型
class Measurement(BaseModel):

    device_id: str = Field(
        min_length=1,
        max_length=20,
        description="设备编号"
    )

    value: float = Field(
        ge=0,
        le=100,
        allow_inf_nan=False,
        description="检测值，单位为毫米"
    )

    unit: str = Field(
        default="mm",
        pattern=r"^mm$",
        description="检测单位"
    )

# 接收检测数据
@app.post("/measurements")
def receive_measurement(data: Measurement):

    return {
        "message": "数据校验通过",
        "data": data.model_dump()
    }
```

### 4.2 逐行理解

`min_length=1`：设备编号不能为空字符串，但尚未限制纯空格字符串。

`max_length=20`：设备编号最长20个字符。

`allow_inf_nan=False`：禁止无穷大和 NaN 等非有限浮点数。

`description`：为字段增加文档说明，本身不参与校验。

`pattern=r"^mm$"`：使用正则表达式限制单位必须为 `mm`。

这里的 `r` 表示 Python 原始字符串（Raw String），常用于正则表达式和 Windows 路径。

### 4.3 启动服务

复用昨天的 Python 环境即可。

```bash
python -m uvicorn main:app --reload
```

浏览器打开：

http://127.0.0.1:8000/docs

展开 `POST /measurements`，点击 `Try it out`。

### 4.4 输入合法数据

```json
{
    "device_id": "DEV001",
    "value": 10.02,
    "unit": "mm"
}
```

预期返回 HTTP 200。

```json
{
    "message": "数据校验通过",
    "data": {
        "device_id": "DEV001",
        "value": 10.02,
        "unit": "mm"
    }
}
```

### 4.5 输入非法数据

```json
{
    "device_id": "DEV001",
    "value": 120,
    "unit": "mm"
}
```

预期返回 HTTP 422，错误结构类似：

```json
{
    "detail": [
        {
            "type": "less_than_equal",
            "loc": ["body", "value"],
            "msg": "Input should be less than or equal to 100",
            "input": 120,
            "ctx": {
                "le": 100
            }
        }
    ]
}
```

| 错误字段 | 含义 |
|--------|--------|
| `type` | 错误类型 |
| `loc` | 错误发生的位置 |
| `msg` | 错误说明 |
| `input` | 实际输入值 |
| `ctx` | 校验规则相关信息 |

## 五、模拟测试

打开本地 `/docs`，依次提交 -1、0、10.02、100、101，记录状态码和错误字段。无须启动服务的口头练习：先预测结果，再用真实 API 验证。

---

## 六、完整课程扩展知识（选学）

以下内容用于知识库积累，不要求今晚全部完成。

### 6.1 FastAPI 请求处理流程

Pydantic 校验发生在业务函数执行之前。因此，非法数据通常不会进入 `receive_measurement()` 函数。

### 6.2 严格模式与宽松模式

Pydantic 默认允许部分类型转换。

```python
class Data(BaseModel):
    value: float
```

输入字符串 `"10.02"`，可能被转换为浮点数 `10.02`。

如果不希望接受数字字符串：

```python
class Data(BaseModel):
    value: float = Field(strict=True)
```

也可以在模型级别开启严格模式：

```python
from pydantic import BaseModel, ConfigDict

class Data(BaseModel):

    model_config = ConfigDict(strict=True)

    value: float
```

工业软件接口需要根据通信协议明确是否允许隐式类型转换，而不是一律使用宽松或严格模式。

### 6.3 Field 与 field_validator 的区别

`Field` 适合简单的声明式约束，而 `field_validator` 适合自定义规则。

例如设备编号必须以 `DEV` 开头：

```python
from pydantic import BaseModel, field_validator

class Measurement(BaseModel):

    device_id: str

    @field_validator("device_id")
    @classmethod
    def validate_device_id(cls, value):

        if not value.startswith("DEV"):
            raise ValueError(
                "设备编号必须以DEV开头"
            )

        return value
```

后续还会学习 `model_validator`，用于多个字段之间的关联校验。

例如：

```python
lower_limit = 10.05
upper_limit = 9.95
```

两个字段分别都是合法数字，但下限大于上限，整体业务结构不合法。这种情况适合模型级校验。

## 七、这些知识在 AI 开发中有什么用？

未来开发企业 RAG 知识库时，可以定义如下请求模型：

```python
from pydantic import BaseModel, Field

class RAGRequest(BaseModel):

    question: str = Field(
        min_length=1,
        max_length=2000
    )

    top_k: int = Field(
        default=3,
        ge=1,
        le=20
    )

    temperature: float = Field(
        default=0.3,
        ge=0,
        le=1
    )
```

| 字段 | AI 应用中的作用 |
|--------|--------|
| question | 用户提出的问题 |
| top_k | 检索相关知识片段的数量 |
| temperature | 模型采样随机性参数 |
| max_length | 限制输入长度 |

这里的 temperature 范围是示例应用自行制定的接口约束，不代表所有大模型都采用相同范围。

将来你的 Qt 客户端、本地 Ollama、Python FastAPI 和 RAG 知识库之间，都可以通过这样的数据模型建立明确的接口契约。

需要注意，数据校验不能替代身份认证、访问控制、敏感数据保护和模型安全策略。

## 八、自动化测试源码（选学）

### test_main.py

```python
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_valid_value():

    response = client.post(
        "/measurements",
        json={
            "device_id": "DEV001",
            "value": 10.02
        }
    )

    assert response.status_code == 200

def test_invalid_value():

    response = client.post(
        "/measurements",
        json={
            "device_id": "DEV001",
            "value": 120
        }
    )

    assert response.status_code == 422

def test_boundary_values():

    for value in [0, 100]:

        response = client.post(
            "/measurements",
            json={
                "device_id": "DEV001",
                "value": value
            }
        )

        assert response.status_code == 200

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

### requirements.txt

```text
fastapi>=0.115,<1
pydantic>=2,<3
uvicorn>=0.30,<1
httpx>=0.27,<1
pytest
```

运行：

```bash
python -m pytest -q
```

预期结果：

```text
4 passed
```

归档核验：四个原始 test 函数均在 FastAPI 0.141.1/Pydantic 2.13.4/httpx 0.28.1 环境直接逐个执行通过；环境没有 pytest，未运行 pytest 命令。

## 九、AI 转岗场景面试题（选学）

[[Day10-面试题]] 中有 12 道新编场景模拟题及参考回答、追问和考点。

## 十、巩固练习（补充新编）

1. `gt=0, le=100` 时 0 和 100 能通过吗？答案：0 拒绝、100 通过。
2. `value=9.90` 在量程内但规格外，是否应当被数据校验拒绝？答案：否，业务判定另行处理。
3. 空字符串与全空格字符串是否都被 min_length=1 拒绝？答案：只有空字符串被拒绝；纯空格需额外规则。
4. `unit` 省略及 `unit=cm` 应返回什么？答案：省略使用 mm，cm 拒绝。

官方参考：[Pydantic Fields](https://docs.pydantic.dev/latest/concepts/fields/) · [FastAPI body fields](https://fastapi.tiangolo.com/tutorial/body-fields/)

---

## 十一、明日预告

**Day11：业务逻辑封装与检测合格判定**

明天将在今天的接口基础上，学习 Python 函数封装、布尔返回值、条件判断和边界值测试，将数据校验与产品合格判定分离。

今天只需要掌握一句话：**BaseModel 定义数据结构，Field 定义字段约束，业务函数负责业务逻辑。**

今晚22:10结束 AI 学习，面试题和扩展知识均为选学，不挤占省考、软考及睡眠时间。
