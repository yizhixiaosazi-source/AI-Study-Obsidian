---
date: 2026-12-22
day: 9
tags: [Python, Pydantic, FastAPI]
---
# Day09 Pydantic 数据模型
[[学习首页]] · [[Day09-FastAPI请求体与POST请求]] · [[Day09-HTTP请求体]] · [[Day06-类型契约与Pydantic]]
~~~python
from pydantic import BaseModel

class Measurement(BaseModel):
    device_id: str
    value: float
    unit: str = "mm"
~~~
必填字段 device_id、value；unit 可省略但不能为 null。默认非严格模式可能转换 "10.02" 为 float；"abc" 不可转换。model_dump() 返回字典，model_dump_json() 返回 JSON 字符串。默认值不会使所有类型都可空。
普通 Python 注解不是运行时校验；Pydantic 会利用注解构造模型、执行验证。Field 可用于数值范围、长度等规则，ConfigDict 可指定严格模式和额外字段策略。校验结构不等于授权或工业测量判定。明日再学习上下限和非法输入。
