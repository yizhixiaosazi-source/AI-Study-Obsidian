# 类型契约与Pydantic

[[Day06-Python类型注解与数据校验]] · [[Day06-面试题]]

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


## 速查
注解供静态工具；BaseModel验证外部输入；Field约束范围；权限独立检查。model_dump为字典，model_dump_json为JSON文本。
