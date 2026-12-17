---
tags: [Python, 技术知识点]
---
# Python对象引用与AI消息结构

[[Day01-Python基础]] · [[Day01-面试题]] · [[学习首页]]

## 1. 环境与执行机制（15分钟）
Python 源码通常由 CPython 编译成字节码，再由解释器执行；动态类型指对象具有类型而变量名绑定对象，不意味着没有类型。C++ 通常在编译期检查静态类型。虚拟环境隔离项目依赖，不是虚拟机。
Windows：`py -3 -m venv .venv`，随后 `.\.venv\Scripts\python.exe --version`。Linux：`python3 -m venv .venv`，随后 `.venv/bin/python --version`。使用解释器的 `-m pip` 避免装错环境。本课仅需标准库。
## 2. 类型与容器（30分钟）
| Python | C++/Qt近似对应 | 区别 |
|---|---|---|
| int | int/qint64 | Python整数任意精度（受内存限制） |
| str | QString | Unicode字符串不可变 |
| list | QVector | 可混合类型、可变 |
| tuple | std::tuple | 元组自身不可变，内部对象仍可能可变 |
| dict | QHash | 键可哈希，保留插入顺序 |
| set | QSet | 去重，无稳定顺序保证 |
| None | nullptr（仅类比） | 表示缺失，不等于0或空字符串 |
`==`比较值，`is`比较身份；判断缺失用 `is None`。布尔值、空容器、0通常为假。切片 [start:stop] 不含 stop，负索引从末尾计数。
## 3. 引用与拷贝（20分钟）
`b=a` 不复制列表；`a.copy()` 只复制外层；deepcopy递归复制常见容器。Qt 隐式共享容器通常在写入时分离，不能直接套用到Python。
```python
from copy import deepcopy
a = [{"content": "原始"}]
b = a.copy()
b[0]["content"] = "修改"
assert a[0]["content"] == "修改"
c = deepcopy(a)
c[0]["content"] = "独立"
assert a[0]["content"] == "修改"
```
## 4. AI场景（10分钟）
聊天接口常使用 role/content 字典列表；system/user/assistant 是协议字段而不是模型自动记忆。每次请求需要应用选择历史；最近N条不是精确token预算。JSON序列化是跨语言通信基础，Qt端可用QJsonDocument。

## 排错
ModuleNotFoundError：检查解释器与python -m pip；TypeError：检查类型而非强行转换；空列表切片合法但[-0:]返回全部，因此显式验证limit。

## 官方参考
https://docs.python.org/3/tutorial/introduction.html

https://docs.python.org/3/tutorial/datastructures.html

https://docs.python.org/3/library/copy.html

https://docs.python.org/3/library/venv.html


## 基础学习顺序
先阅读 [[Day01-Python基础]] 的基础精讲并运行最小示例，再结合本页复习工程原理；最后完成 [[Day01-面试题]]。
