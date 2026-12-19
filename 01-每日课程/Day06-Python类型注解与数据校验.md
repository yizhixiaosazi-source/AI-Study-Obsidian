---
date: 2026-12-19
day: 6
tags: [Python, typing, Pydantic, AI]
---
# Day06 Python类型注解与数据校验
[[学习首页]] · [[Day05-虚拟环境与依赖管理]] · 下一课计划：[[Day07-HTTP与REST基础]]（待发布） · [[Day06-类型契约与Pydantic]]
## 1. 学习目标和时间
周六必学210分钟：复习15、语法70、Pydantic45、项目45、练习和面试35。选学另计。使用Python 3.10+及Pydantic 2.x。
## 2. 前置复习
字典保存键值对，函数return返回对象，类组织字段，JSON loads解析文本，venv隔离依赖。先在终端确认 python --version 和 python -m pip --version。
## 3. 基础精讲
### 3.1 类型注解不是类型转换
```python
count: int = 3
def greet(name: str) -> str:
    return "你好，" + name
print(greet("AI"))
count = "three"
print(type(count))
```
冒号后是预期类型，等号后是实际对象；箭头后是返回类型，函数末尾冒号开始缩进代码块。输出你好，AI和<class 'str'>。Python本身不会因为注解阻止重新绑定字符串；IDE或Pyright等静态检查工具可以提前提示。int("3")才执行转换。小练习：把greet(123)传入，观察TypeError；它来自字符串拼接而非注解。
### 3.2 容器类型
```python
names: list[str] = ["A", "B"]
scores: dict[str, float] = {"A": 0.9}
point: tuple[int, int] = (1, 2)
tags: set[str] = {"AI"}
print(scores["A"])
```
方括号在注解中描述元素类型，不是下标访问；dict两个参数分别为键和值。tuple[int,int]表示固定两项；tuple[int,...]表示任意长度整数元组。输出0.9。list[str]不自动拒绝append(1)。Python 3.9以前常见typing.List等写法。
### 3.3 联合类型、None、默认值
```python
def find(name: str) -> str | None:
    if name == "A":
        return "模拟文档"
    return None
result = find("B")
if result is None:
    print("未找到")
```
竖线表示允许两种类型，Python3.10+支持；Optional[str]等价于str | None。None是缺失对象，不等于空字符串或0。参数可省略取决于是否有默认值，例如 def f(note: str | None = None)。输出未找到。小练习：find("A")返回什么？答案：模拟文档。
### 3.4 Literal、Any、isinstance
```python
from typing import Literal, Any
mode: Literal["keyword", "vector"] = "vector"
raw: Any = {"query": "AI"}
print(isinstance(raw, dict))
print(isinstance(True, int))
```
Literal描述有限取值；Any放宽静态检查，不代表数据安全。isinstance执行运行时类型判断，两个输出均为True，因为bool是int的子类。不能用isinstance(raw,list[str])检查元素；需要逐项检查或校验库。小练习：如何拒绝bool作为整数？严格判断type(x) is int，或使用适当的校验器。
### 3.5 安装Pydantic并认识BaseModel
在项目目录创建venv，Windows PowerShell执行：
```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install "pydantic>=2,<3"
.\.venv\Scripts\python.exe -c "import pydantic; print(pydantic.__version__)"
```
Linux用python3创建，执行.venv/bin/python替代Windows路径。版本范围选择2.x，不承诺跨平台锁定；部署前按Day05冻结并审核依赖。
```python
from pydantic import BaseModel, ValidationError
class Request(BaseModel):
    query: str
    top_k: int = 3
r = Request(query="AI", top_k="2")
print(r.top_k, type(r.top_k))
print(r.model_dump())
```
BaseModel是校验基类，继承后字段注解会参与运行时验证。默认宽松模式可能转换字符串数字；输出2 <class 'int'>和字典。model_dump返回Python字典，model_dump_json返回JSON字符串；model_validate接收Python对象，model_validate_json接收JSON文本或字节。ValidationError是校验失败异常。
### 3.6 Field约束和严格模式
```python
from pydantic import BaseModel, Field, ConfigDict, ValidationError
class Request(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")
    query: str = Field(min_length=1)
    top_k: int = Field(default=3, ge=1, le=20)
try:
    Request(query="AI", top_k="2")
except ValidationError as exc:
    print(exc.errors()[0]["type"])
```
Field设置字段规则，ge/le分别是大于等于/小于等于，min_length限制长度。strict=True减少隐式转换，具体规则依类型及Python/JSON输入而异；extra=forbid拒绝未声明字段。输出int_type。空白字符串还需strip；默认值校验可通过validate_default配置。不要把校验当权限控制。
### 3.7 必填、可空与可省略
|声明|可省略|可为None|
|---|---|---|
|name: str|否|否|
|note: str \| None|否|是|
|note: str \| None = None|是|是|
|top_k: int = 3|是|否|
列表默认值建议Field(default_factory=list)，工厂函数每次创建新列表。小练习：把必填query删掉，观察missing错误。
## 4. AI实际用途
Qt JSON请求 → Pydantic边界校验 → 检索业务函数 → 模拟结果。未来FastAPI利用模型描述请求结构；Agent工具可利用JSON Schema描述参数，但执行前仍要校验和授权。工业数值必须另行确认单位、有限性和规程精度。
## 5. C++/Qt对照
C++静态类型由编译器约束，Python注解主要供工具和框架使用。QJsonObject读取后需手动检查字段，Pydantic将常见结构规则集中声明；两者均需要业务校验。
## 6. 进阶选学
model_json_schema()生成JSON Schema；field_validator适合自定义单字段规则，model_validator适合跨字段规则。TypedDict描述字典结构但不自动验证。赋值后默认不重新验证，可研究validate_assignment；嵌套对象与原地修改仍需谨慎。
## 7. 独立项目：模拟知识库检索请求校验
目录：07-完整项目源码/Day06/{main.py,test_main.py,requirements.txt}。不调用模型，不读取企业数据。
### 完整源码 main.py
```python
from typing import Literal
from pydantic import BaseModel, ConfigDict, Field, ValidationError

class SearchRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True,
                              str_strip_whitespace=True)
    query: str = Field(min_length=1, max_length=500)
    top_k: int = Field(default=3, ge=1, le=20)
    mode: Literal["keyword", "vector"] = "vector"
    tags: list[str] = Field(default_factory=list)

def search(request: SearchRequest) -> list[str]:
    # 模拟检索，不连接真实知识库
    documents = ["模拟规程A", "模拟规程B", "模拟规程C"]
    return documents[:request.top_k]

def main() -> None:
    for raw in [{"query": "平面度", "top_k": 2},
                {"query": " ", "top_k": "2"}]:
        try:
            request = SearchRequest.model_validate(raw)
            print(request.model_dump_json())
            print(search(request))
        except ValidationError as exc:
            print([(e["loc"], e["type"]) for e in exc.errors()])

if __name__ == "__main__":
    main()
```
逐步理解：ConfigDict声明模型规则；query去掉两端空白后检查长度；top_k限制数量；Literal限制检索模式；default_factory创建标签列表。model_validate将外部字典转换为模型或抛异常。search仅演示切片，不是真实检索，mode和tags暂不参与计算。错误仅输出位置和类型，避免泄露原始内容。
### 完整测试 test_main.py
```python
import unittest
from pydantic import ValidationError
from main import SearchRequest, search

class TestRequest(unittest.TestCase):
    def test_valid(self):
        r = SearchRequest(query="平面度", top_k=2)
        self.assertEqual(len(search(r)), 2)

    def test_invalid(self):
        for raw in [{"query": " "}, {"query": "a", "top_k": "2"},
                    {"query": "a", "top_k": 21}, {"query": "a", "admin": True},
                    {"query": "a", "mode": "unknown"}, {}]:
            with self.subTest(raw=raw):
                with self.assertRaises(ValidationError):
                    SearchRequest.model_validate(raw)

    def test_independent_lists(self):
        a, b = SearchRequest(query="a"), SearchRequest(query="b")
        a.tags.append("demo")
        self.assertEqual(b.tags, [])

if __name__ == "__main__":
    unittest.main()
```
requirements.txt内容：pydantic>=2,<3
在Day06目录创建虚拟环境并安装依赖，然后运行python main.py和python -m unittest -v（使用已激活环境或完整解释器路径）。预期第一组返回两条模拟文档，第二组报告query与top_k错误；三个测试方法通过，其中非法输入含六个子测试。实际运行结果以本机为准。
## 8. 分层练习及详细答案
基础：写接收list[int]并返回int的函数。答案 def total(values: list[int]) -> int: return sum(values)。注解不验证元素。
提高：让备注可省略且可空。答案 note: str | None = None；仅写联合类型仍必填。
工程：拒绝额外字段、限制top_k为1至10。答案 ConfigDict(extra="forbid",strict=True) 与 Field(default=3,ge=1,le=10)，测试0、1、10、11、字符串和额外字段。
挑战：为什么通过校验仍可能泄露文档？答案：结构校验不检查用户是否有权访问文档，检索前后都应执行权限约束。
## 9. 常见错误
ModuleNotFoundError：检查解释器及python -m pip show pydantic。AttributeError: model_dump：确认是否使用v1。ValidationError：查看errors()中的loc/type，避免将敏感输入写日志。TypeError: isinstance参数化泛型：改用容器检查与元素验证。
## 10. 场景面试
[[Day06-面试题]] 共12道，先独立回答再看参考答案。
## 11. 官方资源
- https://docs.python.org/3/library/typing.html
- https://typing.python.org/en/latest/spec/annotations.html
- https://pydantic.dev/docs/validation/latest/get-started/
- https://pydantic.dev/docs/validation/latest/concepts/strict_mode/
## 12. 总结和验收
- [ ] 能读懂变量、参数、返回值和容器注解
- [ ] 区分注解、转换、校验、授权
- [ ] 能区分必填与可空
- [ ] 能编写BaseModel和Field约束
- [ ] 运行项目与三个测试方法
- [ ] 独立回答至少5道场景面试题
