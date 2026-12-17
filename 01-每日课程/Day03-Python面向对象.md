---
date: 2026-12-16
day: 3
tags: [AI转岗, Python, 每日课程]
---
# Day03-Python面向对象

[[学习首页]] · [[Day02-函数与模块化]] · [[Day04-异常处理与JSON持久化]] · [[Day03-面向对象与Agent工具接口]] · [[Day03-面试题]]

目标：从零掌握基础语法，并能解释它在AI开发中的用途。必学约90–120分钟，后续实战或进阶阅读可拆分为选学。

## 基础精讲：从函数到类

## 1. 为什么需要类（15分钟）

函数负责行为，类把状态与行为组织在一起。比如聊天会话有自己的ID和消息列表，还需要添加、清空、查询方法。类是定义，实例是根据定义创建的具体对象。

```python
class Session:
    def __init__(self, name):
        self.name = name
        self.messages = []

    def add(self, text):
        self.messages.append(text)

a = Session("A")
b = Session("B")
a.add("你好")
print(a.messages)  # ['你好']
print(b.messages)  # []
```

class 后是类名，惯例使用 PascalCase。__init__ 在创建实例后初始化字段；self 是当前对象的引用，类似 Qt/C++ 的 this，但方法定义中需要显式写。a.add("你好") 近似 Session.add(a,"你好")。self.name 与局部变量 name 不同：前者跟随实例保存。Python 不需要在类开头统一声明成员变量。

## 2. 实例属性、类属性与方法（20分钟）

```python
class Tool:
    category = "inspection"   # 类属性
    def __init__(self, name):
        self.name = name     # 实例属性

    def describe(self):
        return self.name

    @classmethod
    def create_default(cls):
        return cls("平面度")

    @staticmethod
    def is_valid(value):
        return value >= 0

tool = Tool.create_default()
print(tool.describe())
print(Tool.is_valid(0.02))
```

实例方法需要 self；类方法通过 cls 获得当前类，常用于工厂构造；静态方法没有自动传入的 self 或 cls，适合与类相关的纯工具逻辑。装饰器 @ 是对函数的转换，今天先记用法。

不要把 messages=[] 写成类属性，否则各实例可能共享同一列表。Python __init__ 不能返回非 None 值；__new__ 创建实例是进阶内容。

## 3. 封装与属性（15分钟）

```python
class Counter:
    def __init__(self):
        self._count = 0
    @property
    def count(self):
        return self._count
    def add(self):
        self._count += 1

c = Counter()
c.add()
print(c.count)
```

_count 是非公开约定，不等于 C++ private；双下划线触发名称改写，也不是安全机制。@property 让读取方法像访问属性，未定义 setter 时不能正常直接赋值。Qt Q_PROPERTY 还包含元对象功能，不是完全等价。

## 4. 继承、重写和多态（20分钟）

```python
class BaseTool:
    def __init__(self, name):
        self.name = name
    def run(self):
        return "基础执行"

class InspectTool(BaseTool):
    def __init__(self, name):
        super().__init__(name)
    def run(self):
        return self.name + "执行检测"

tool = InspectTool("平面度")
print(tool.run())
```

子类复用父类属性和方法；同名方法覆盖父类实现。super() 依照方法解析顺序 MRO 找下一实现。多态指调用同一接口时，不同对象提供各自行为。Python 不要求 virtual 关键字。ABC/abstractmethod 可强制具体子类实现抽象方法。

## 5. 组合、依赖注入与测试（15分钟）

```python
class Assistant:
    def __init__(self, tool):
        self.tool = tool
    def answer(self):
        return self.tool.run()
assistant = Assistant(InspectTool("圆度"))
print(assistant.answer())
```

Assistant「拥有」tool，而不是「属于」Tool，所以使用组合。构造时从外部传入依赖是依赖注入。未来可替换本地模型、知识库、工具实现而不改主流程。面向对象不是为了把所有函数变成类；无状态计算用普通函数更简单。

---

## 进阶复习与工程原理（选学）

### 1. 类与实例（25分钟）
self类似C++ this，但显式出现在实例方法定义中；调用obj.method()时Python自动绑定实例。__new__负责创建对象，__init__负责初始化。实例属性通常在__init__赋值，类属性由实例共享；可变类属性容易造成跨会话污染。
单下划线是非公开约定，双下划线触发名称改写而非安全隔离。@property提供属性式访问，可只读；Qt Q_PROPERTY还涉及元对象系统，不能完全等同。
### 2. 方法和继承（25分钟）
实例方法接受self，classmethod接受cls（适合替代构造器），staticmethod不自动绑定实例或类。super()按MRO查找下一个实现，不一定是直接父类；多继承需协作式调用。
ABC与abstractmethod可限制未实现抽象方法的子类实例化，近似C++纯虚函数。鸭子类型关注对象是否提供所需行为；类型注解可配合Protocol静态检查。
### 3. 组合与依赖注入（20分钟）
InspectionAssistant持有Session和Tool，而不是继承二者；外部注入工具使业务层能切换判定策略和测试替身。C++可用接口指针或引用实现，Python无需显式虚函数声明。Agent工具未来可由统一run接口包装，模型输出不能直接当成可信参数。

## 完整实操源码
源码目录：07-完整项目源码/Day03/main.py。Python 3.10+，标准库，无需联网或真实模型。

```python
from abc import ABC, abstractmethod
from copy import deepcopy
from decimal import Decimal

class ChatSession:
    def __init__(self, session_id):
        self.session_id = session_id
        self._messages = []
    def add(self, role, content):
        if role not in ("user", "assistant") or not content.strip():
            raise ValueError("非法消息")
        self._messages.append({"role": role, "content": content})
    @property
    def count(self):
        return len(self._messages)
    def recent(self, limit=4):
        if limit <= 0:
            raise ValueError("limit必须为正")
        return deepcopy(self._messages[-limit:])

class InspectionTool(ABC):
    @abstractmethod
    def run(self, value, tolerance):
        pass

class UpperLimitTool(InspectionTool):
    def run(self, value, tolerance):
        v, t = Decimal(str(value)), Decimal(str(tolerance))
        if not v.is_finite() or not t.is_finite() or min(v,t)<0:
            raise ValueError("非法数据")
        return {"passed": v <= t, "margin": str(t-v)}

class InspectionAssistant:
    def __init__(self, session, tool):
        self.session, self.tool = session, tool
    def inspect(self, value, tolerance):
        result = self.tool.run(value, tolerance)
        self.session.add("user", f"{value}/{tolerance}")
        self.session.add("assistant", "合格" if result["passed"] else "不合格")
        return result

if __name__ == "__main__":
    a, b = ChatSession("a"), ChatSession("b")
    agent = InspectionAssistant(a, UpperLimitTool())
    assert agent.inspect("0.025", "0.025")["passed"]
    assert not agent.inspect("0.032", "0.030")["passed"]
    assert a.count == 4 and b.count == 0
    print(a.recent())
```

运行：`python main.py`。断言通过且无未处理异常为基本验收；先自行实现再对照。

## 常见错误
TypeError missing self：检查方法签名和调用方式；AttributeError：检查初始化；多个会话共享消息：检查是否把列表定义成类属性。

## 练习与参考答案
1. 实现clear：self._messages.clear()。
2. 替代构造器：@classmethod def create(cls, session_id): return cls(session_id)（实际工程可加入ID校验）。
3. 实现BilateralTool：将有符号偏差v与非负公差t比较abs(v)<=t，先检查有限数值。
4. 注入假工具，其run固定返回passed=True，验证Assistant不依赖具体工具类。

## 场景面试与复盘
请完成 [[Day03-面试题]] 中10道场景题，先答再看解析。

## 官方资源
- https://docs.python.org/3/tutorial/classes.html
- https://docs.python.org/3/library/abc.html
- https://docs.python.org/3/library/functions.html#property

## 验收清单
- [ ] 能脱离笔记解释核心概念及C++/Qt区别
- [ ] 独立编写并运行完整源码
- [ ] 修改输入验证边界及异常行为
- [ ] 完成练习并口述面试题
- [ ] 将个人疑问记录到错题目录
