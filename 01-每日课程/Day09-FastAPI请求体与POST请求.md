---
date: 2026-12-22
day: 9
tags: [Python, FastAPI, HTTP, Pydantic, AI]
---
# Day09 FastAPI 请求体与 POST 请求

[[学习首页]] · [[Day08-FastAPI从零入门]] · [[Day09-HTTP请求体]] · [[Day09-Pydantic数据模型]] · [[Day09-面试题]] · 下一课：Pydantic 校验上下限

> 本课按当天已推送的内容重新归档；核心源码与原课程一致，截断的练习及面试部分按原目标重建。所有数据均为模拟数据。当前接口仅接收数据，不执行合格判定、保存数据或访问设备。

## 1. 今日必做任务（21:30–22:10，40分钟）
| 时间 | 任务 | 验收 |
|---|---|---|
| 5分钟 | 回顾 GET 与 POST | 口头区别查询与提交 |
| 10分钟 | 请求体与 Pydantic | 读懂 Measurement 类与字段 |
| 15分钟 | 编写并启动 API | Uvicorn 正常监听 |
| 10分钟 | Swagger 调用 | 提交模拟数据，收到200 |
忙碌版（21:40–22:00）：复制 main.py、启动服务、在 Swagger 中执行一次合法 POST 请求；完成即结束。晨间通勤只阅读，不打开电脑。以下完整知识归档与面试题为选学。

## 2. 前置知识复习
Day08 已介绍 FastAPI、Uvicorn、路由装饰器、路径/查询参数。Day06 的 Pydantic 能基于注解执行解析与校验。Day07 HTTP 介绍请求方法、头、正文与状态码。GET 通常读取资源，POST 提交数据或执行处理；HTTP 并不要求所有 POST 必须创建资源。

## 3. 基础精讲
### 3.1 请求体（Request Body）
请求体是 HTTP 消息中承载业务数据的部分，不同于请求头和 URL。Qt 工业检测客户端提交模拟直径：
~~~json
{"device_id":"DEV001","value":10.02,"unit":"mm"}
~~~
POST /measurements 的 Content-Type 为 application/json。服务端返回状态码和 JSON。JSON 是文本表示，Python 字典是运行时对象；网络传输实际为字节。

~~~mermaid
flowchart TD
  A["Qt / Swagger 客户端"] --> B["POST /measurements, JSON请求体"]
  B --> C["FastAPI 路由与解析"]
  C --> D["Pydantic 类型校验"]
  D --> E["业务函数 receive_measurement"]
  E --> F["HTTP 200 + JSON 响应"]
  D -- "非法输入" --> G["HTTP 422"]
~~~

### 3.2 三种常见参数来源
| 类型 | 例子 | 用途 |
|---|---|---|
| Path 路径参数 | /devices/001 | 指定设备编号 |
| Query 查询参数 | /devices?page=1 | 分页、筛选 |
| Body 请求体 | JSON 对象 | 提交复杂业务数据 |
请求体适合模型问答中的 question、top_k、messages 等字段；不能因为数据放在请求体而认为其保密，仍需受控网络、合适的传输保护与授权。

### 3.3 Pydantic BaseModel
~~~python
from pydantic import BaseModel

class Measurement(BaseModel):
    device_id: str
    value: float
    unit: str = "mm"

data = Measurement(device_id="DEV001", value=10.02)
print(data.value)
print(data.unit)
print(data.model_dump())
~~~
预期输出：
~~~text
10.02
mm
{'device_id': 'DEV001', 'value': 10.02, 'unit': 'mm'}
~~~
from/import 导入指定对象；class 定义类；(BaseModel) 表示继承，字段的冒号后是类型注解。str 是字符串，float 是浮点数；没有默认值的 device_id、value 必填，unit 默认 mm。构造对象后用点访问属性。model_dump() 返回 Python 字典，model_dump_json() 返回 JSON 字符串。
普通 Python 类型注解本身不强制运行时验证，Pydantic 则使用注解进行解析和校验。

### 3.4 合法与非法输入
| 输入 value | 默认非严格模式预期 |
|---|---|
| 10.02 | 200，转为浮点数 |
| "10.02" | 200，可转换为浮点数 |
| "abc" | 422，无法转换 |
| 未提供 | 422，缺少必填字段 |
Pydantic 默认可能发生类型转换；需要严格约束时可使用 ConfigDict(strict=True)。今日不启用严格模式，专注请求体结构；明日将学习 Field 的上下限。当前模型未限制设备编号格式、单位、数值范围或有限性，因此不可用于真实检测判定（NaN/Infinity 也需要额外防范）。
练习：省略 unit 时值是什么？答：默认 mm；显式传 null 不等于省略，str 字段无法接收 None。

### 3.5 装饰器及请求体绑定
~~~python
@app.post("/measurements")
def receive_measurement(data: Measurement):
    return {"message": "检测数据接收成功", "data": data.model_dump()}
~~~
@app.post 是装饰器，定义方法与资源路径的对应关系；函数参数 data: Measurement 声明 Pydantic 模型，FastAPI 将 JSON 请求体解析为 Measurement 实例。return 返回字典，框架将其序列化成 JSON。若校验失败，正常业务函数一般不会执行。
默认 HTTP 200 表示处理成功；今天接口不保存记录，所以不宣称创建持久资源，未来真正创建时可以明确选择201。

## 4. 独立项目：工业检测数据接收接口
- [main.py](../07-完整项目源码/Day09/main.py)
- [requirements.txt](../07-完整项目源码/Day09/requirements.txt)
- [test_main.py](../07-完整项目源码/Day09/test_main.py)

### main.py（必做）
~~~python
from fastapi import FastAPI
from pydantic import BaseModel

# 创建 FastAPI 应用对象
app = FastAPI(title="工业检测数据接口")

# 定义请求体的数据结构
class Measurement(BaseModel):
    device_id: str
    value: float
    unit: str = "mm"

# 定义 POST 接口
@app.post("/measurements")
def receive_measurement(data: Measurement):
    return {
        "message": "检测数据接收成功",
        "data": data.model_dump()
    }
~~~

Windows PowerShell 中进入项目目录。若昨日已有环境可复用，否则：
~~~powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn main:app --reload
~~~
银河麒麟 Linux 使用 python3 -m venv .venv 和 .venv/bin/python 对应解释器；公司离线环境需事前准备匹配平台的依赖包。
main 指 main.py 模块，app 是应用对象，--reload 用于开发时检测源码变化。默认回环地址 127.0.0.1:8000，仅本机访问。启动终端不要关闭。
浏览器访问 http://127.0.0.1:8000/docs → 展开 POST /measurements → Try it out → 填入以下 JSON → Execute：
~~~json
{"device_id":"DEV001","value":10.02,"unit":"mm"}
~~~
预期 HTTP 200：
~~~json
{"message":"检测数据接收成功","data":{"device_id":"DEV001","value":10.02,"unit":"mm"}}
~~~
另试 value 为 "abc" 或删除 value，预期 HTTP 422。忙碌版仅执行第一组即完成。此接口不需要真实设备和大模型。

### requirements.txt（选做测试）
~~~text
fastapi>=0.115,<1
uvicorn>=0.30,<1
pydantic>=2,<3
httpx>=0.27,<1
pytest
~~~
### test_main.py（选做）
~~~python
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_valid_measurement():
    response = client.post("/measurements", json={"device_id": "DEV001", "value": 10.02})
    assert response.status_code == 200
    assert response.json() == {
        "message": "检测数据接收成功",
        "data": {"device_id": "DEV001", "value": 10.02, "unit": "mm"}
    }
    # 默认宽松模式允许数字字符串
    response = client.post("/measurements", json={"device_id": "DEV001", "value": "10.02"})
    assert response.status_code == 200
    assert response.json()["data"]["value"] == 10.02

def test_invalid_measurement():
    response = client.post("/measurements", json={"device_id": "DEV001", "value": "abc"})
    assert response.status_code == 422

def test_missing_value():
    response = client.post("/measurements", json={"device_id": "DEV001"})
    assert response.status_code == 422
~~~
使用当前虚拟环境的 python -m pytest -q，预期 3 passed。测试在进程内调用接口，不需要启动 Uvicorn；不代表已验证真实网络或部署。测试包括合法数字及数字字符串转换、非法文本、缺失字段，验证完整响应和422状态。

## 5. AI 实际用途
工业检测 API 接收 device_id/value/unit；未来 AI API 请求可能接收 {"question":"如何校准设备？","top_k":3}。Qt 客户端不需要替换为 Web 界面，可以继续使用 C++/Qt，并通过 HTTP 调用 Python 的 RAG、Ollama 与 Agent。后端先验证参数，再进行授权、检索、模型调用以及响应构造。应用不能把模型生成结果直接当作检测判定依据。

## 6. C++/Qt 对照（选学）
~~~cpp
QJsonObject obj;
obj.insert("device_id", "DEV001");
obj.insert("value", 10.02);
obj.insert("unit", "mm");
QByteArray body = QJsonDocument(obj).toJson(QJsonDocument::Compact);
~~~
Python 端：
~~~python
import json
data = {"device_id":"DEV001", "value":10.02, "unit":"mm"}
body = json.dumps(data)
~~~
QJsonObject 对应 dict；QJsonArray 对应 list；QString 对应 str；double 通常对应 Python float；QJsonDocument::toJson 返回 QByteArray，json.dumps 返回 str，网络发送需正确 UTF-8 编码。Qt 使用 QNetworkRequest 设置 Content-Type、QNetworkAccessManager::post 发送，处理 finished 信号，避免阻塞 UI 线程。

## 7. 进阶选学：嵌套结构
~~~python
from typing import List
from pydantic import BaseModel

class Item(BaseModel):
    name: str
    value: float

class Report(BaseModel):
    device_id: str
    items: List[Item]
~~~
List[Item] 表示列表元素须符合 Item 模型。在 Python 3.9+ 也可以写 list[Item]。请求例：
~~~json
{"device_id":"DEV001","items":[{"name":"直径","value":10.02},{"name":"圆度","value":0.003}]}
~~~
对话历史 messages 列表也可用类似嵌套模型描述。今日不用修改项目，先理解结构。

## 8. 分层练习与详细答案（选学）
1. 基础：为什么要继承 BaseModel？答：使字段声明参与 Pydantic 运行时解析/校验，支持序列化、schema 生成；普通类注解不强制检查。
2. 基础：unit 未提供和 null 有何区别？答：未提供使用默认 mm；null 不满足 str 约束。
3. 提高：增设备注字段可不传且允许 null。答：note: str | None = None，需要 Python 3.10+；只写联合类型仍可能必填。
4. 提高：value="10.02" 为什么默认能通过？答：宽松模式尝试把数字字符串转为浮点数；若协议要求数字类型，后续开启严格模式并测试。
5. 工程：要确保检测单位只能毫米，怎么改？答：可使用 Literal["mm"] 或单位枚举，明确转换及校验规则；实际判定应遵循工艺规程、精度和单位约定。
6. 挑战：提交两次同样的请求是否会重复存数据？答：当前只回显不保存，无持久化副作用；以后若写入数据库，需要设计唯一业务键或幂等机制，不能盲目重试。

## 9. 排错
- 404：路径不对，查看 /docs；405：方法错误。
- 422：字段缺失、类型错误等，查看 detail 中 loc/type；日志不应暴露真实检测数据。
- ModuleNotFoundError：VS Code 解释器与 pip 环境不一致，用 python -m pip show 检查。
- Error loading ASGI app：检查目录、main.py、app 变量及 import。
- Address already in use：改端口并同步客户端；不要在不受控网络公开模拟服务。
- 返回200不代表检测合格：目前仅接收和回显，未实现业务判定。

## 10. 场景面试（选学）
[[Day09-面试题]] 共10道模拟社招题，并非真实题库。用现象—原因—方案—验证结构回答，不要求今晚全部完成。

## 11. 官方资源
- https://fastapi.tiangolo.com/tutorial/body/
- https://fastapi.tiangolo.com/tutorial/testing/
- https://docs.pydantic.dev/latest/concepts/models/

## 12. 总结及验收
- [ ] 能区分请求体、路径参数和查询参数
- [ ] 能读懂 BaseModel 中的类型注解和默认值
- [ ] 成功启动并调用 POST /measurements
- [ ] 能解释200与422，以及为何200不代表检测合格
- [ ] 选做：运行3个接口测试
- [ ] 选做：复习场景面试
