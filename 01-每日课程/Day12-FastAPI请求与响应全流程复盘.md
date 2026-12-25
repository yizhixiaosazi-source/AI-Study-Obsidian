---
date: 2026-12-25
day: 12
tags: [Python, FastAPI, HTTP, Pydantic, 工业检测, 复盘]
---
# Day12｜FastAPI 请求与响应全流程复盘

2026年12月25日 · 星期五

第一阶段：Python 与 FastAPI

**Day12 / Day90**

课程推送进度13.3%，不代表实际学习完成率。

> 按当天已推送的课程补归档。保留原始源码和测试；无法读取的交互练习及面试题以新编题明确标注。仅用模拟数据。本地同步未验证。

## 一、今日必做任务：仅10分钟

今天是周五，不学习新的知识，不安装第三方库，不要求打开电脑，也不要求补做之前的练习。

## 今日口述复习

10分钟

---

- [ ] 复述客户端发送请求
- [ ] 复述数据校验
- [ ] 复述业务函数
- [ ] 复述响应序列化

**忙碌版（3分钟）：** 能够不看资料说出“客户端发送请求→后端校验数据→执行业务逻辑→返回结果”即可。

## 二、一张图复习过去四天的知识

| 日期 | 已安排的知识点 | 核心作用 |
|--------|--------|--------|
| Day08 | FastAPI、GET | 创建后端接口 |
| Day09 | POST、BaseModel | 接收结构化数据 |
| Day10 | Field、Pydantic | 校验输入是否合法 |
| Day11 | def、return、bool | 实现独立业务逻辑 |
| Day12 | 全流程复盘 | 理解各模块如何协作 |

## 三、今日复习自测

## 基础知识自测

> 原交互自测正文不可读取，以下为归档时新编的口述参考题，无需电脑。

1. 谁发出 HTTP 请求？Qt 客户端。
2. POST 的 JSON 如何进入程序？FastAPI 按 Pydantic 模型解析请求体。
3. value=-1 和 value=9.94 的处理相同吗？前者 422，后者 HTTP 200 且 qualified=false。
4. 为什么把 is_qualified 独立封装？复用与测试；将业务逻辑与网络解耦。
5. Python True 如何出现在响应？序列化为 JSON true。


**完成以上复习，今天的必学任务就结束了。** 下面的内容全部作为知识库扩展材料，不占用今晚学习时间。

---

# 完整课程归档（选学）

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

## 五、独立项目：最小工业检测后端

这是前几天知识点的综合示例，供周末实操时参考。

### 5.1 项目结构

```text
Day12/
├── main.py
├── measurement.py
├── test_main.py
└── requirements.txt
```

### 5.2 measurement.py

```python
def is_qualified(
    value: float,
    lower: float,
    upper: float
) -> bool:
    return lower <= value <= upper
```

这里采用固定且合法的模拟公差参数，因此暂时不增加动态公差配置校验。

### 5.3 main.py

```python
from fastapi import FastAPI
from pydantic import BaseModel, Field

from measurement import is_qualified

app = FastAPI()

class Measurement(BaseModel):
    device_id: str = Field(min_length=1)

    value: float = Field(
        ge=0,
        le=100,
        allow_inf_nan=False
    )

@app.post("/measurements")
def receive_measurement(data: Measurement):

    qualified = is_qualified(
        data.value,
        9.95,
        10.05
    )

    return {
        "device_id": data.device_id,
        "value": data.value,
        "qualified": qualified
    }
```

### 5.4 requirements.txt

```text
fastapi>=0.115,<1
pydantic>=2,<3
uvicorn>=0.30,<1
httpx>=0.27,<1
pytest>=8,<10
```

### 5.5 运行方式

```bash
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload
```

银河麒麟系统如果没有 `python` 命令，可使用 `python3` 或虚拟环境中的 Python。

浏览器访问：

[http\://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

输入模拟检测数据：

```json
{
    "device_id": "DEV001",
    "value": 10.02
}
```

预期响应：

```json
{
    "device_id": "DEV001",
    "value": 10.02,
    "qualified": true
}
```

注意：Python 中使用 `True`，JSON 中使用 `true`。FastAPI 会自动完成相应的序列化转换。

## 六、接口模拟（静态复习）

POST /measurements，无真实设备数据。输入 10.02：HTTP 200，qualified=true；9.94：HTTP 200，qualified=false；101：HTTP 422。注意：合法输入不等于产品合格。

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

## 九、未来企业 AI 应用架构

目标架构示意，并非已经完成的部署。实际项目还需要权限、日志、网络隔离和数据保护。

你现在学习的 FastAPI 就是连接原有工业软件与未来 AI 能力的重要一层。

## 十、专业场景面试题（12道）

原交互题正文不可读取，归档时新增 12 道场景模拟题、参考回答与追问考点，见 [[Day12-面试题]]。不是企业真题，今日不必背诵。

## 十一、官方资源

| 学习资料 | 对应知识 |
|--------|--------|
| [Python 官方中文教程](https://docs.python.org/zh-cn/3/tutorial/) | Python 基础 |
| [FastAPI 官方教程](https://fastapi.tiangolo.com/tutorial/) | HTTP 接口开发 |
| [Pydantic 官方文档](https://docs.pydantic.dev/latest/) | 数据校验 |
| [FastAPI 测试教程](https://fastapi.tiangolo.com/tutorial/testing/) | TestClient |
| [Qt 5 QNetworkAccessManager](https://doc.qt.io/qt-5/qnetworkaccessmanager.html) | Qt 网络通信 |

## 十二、Obsidian 归档

[[学习首页]] · [[Day11课程索引]] · [[Day12课程索引]] · [[Day12-FastAPI请求与响应全流程复盘]] · [[Day12-HTTP请求处理生命周期]] · [[Day12-数据校验与业务判定]] · [[Day12-面试题]]

上一课：[[Day11-Python函数封装与合格判定]]。下一课 Day13 串联输入、校验、业务判定。源码、测试与依赖请从 [[Day12课程索引]] 打开。

## 十三、周末学习预告

| 日期 | 课程 | 必学时间 |
|--------|--------|--------|
| 12月26日 | Day13：串联输入、校验、业务判定与接口测试 | 75分钟 |
| 12月27日 | Day14：完成工业检测 FastAPI 服务及阶段复盘 | 75分钟 |
| 12月28日 | Day15：调用 Ollama 本地大模型 | 40分钟 |

周日结束第一阶段，周一正式进入大模型 API 应用开发。

**今天记住一句话就够了：FastAPI 负责通信，Pydantic 负责校验，业务函数负责计算，JSON 负责传递结果。**

今天是圣诞节，复习10分钟就收工，不用给自己额外加课。
