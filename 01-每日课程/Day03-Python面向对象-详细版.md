---
date: 2026-12-16
day: 3
tags: [AI转岗, Python, 每日课程]
---
# Day03-Python面向对象-详细版

[[学习首页]] · [[Day02-函数与模块化-详细版]] · [[Day04-异常处理与JSON持久化-详细版]] · [[Day03-面向对象与Agent工具接口]] · [[Day03-面试题]]

目标：理解本课原理并独立实现模拟AI应用组件。建议理论与示例约70–95分钟，实操及复习约25–40分钟；超时部分选学。

## 1. 类与实例（25分钟）
self类似C++ this，但显式出现在实例方法定义中；调用obj.method()时Python自动绑定实例。__new__负责创建对象，__init__负责初始化。实例属性通常在__init__赋值，类属性由实例共享；可变类属性容易造成跨会话污染。
单下划线是非公开约定，双下划线触发名称改写而非安全隔离。@property提供属性式访问，可只读；Qt Q_PROPERTY还涉及元对象系统，不能完全等同。
## 2. 方法和继承（25分钟）
实例方法接受self，classmethod接受cls（适合替代构造器），staticmethod不自动绑定实例或类。super()按MRO查找下一个实现，不一定是直接父类；多继承需协作式调用。
ABC与abstractmethod可限制未实现抽象方法的子类实例化，近似C++纯虚函数。鸭子类型关注对象是否提供所需行为；类型注解可配合Protocol静态检查。
## 3. 组合与依赖注入（20分钟）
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

## 面试题与答案
1. **self为何显式？** 实例方法是绑定方法，实例作为首个参数传入。
2. **__new__和__init__？** 创建与初始化。
3. **类属性与实例属性？** 前者共享，后者属于实例。
4. **property作用？** 将方法包装为属性访问，可控制读写。
5. **super如何查找？** 按MRO而非固定父类。
6. **ABC作用？** 定义抽象契约并阻止未实现类实例化。
7. **组合为何适合Agent？** 可替换工具、模型、存储并独立测试。
8. **鸭子类型是什么？** 按行为而非名义继承关系使用对象。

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
