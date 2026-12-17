---
date: 2026-12-14
day: 1
tags: [AI转岗, Python, 每日课程]
---
# Day01-Python基础-详细版

[[学习首页]] · [[学习首页]] · [[Day02-函数与模块化-详细版]] · [[Day01-Python对象引用与AI消息结构]] · [[Day01-面试题]]

目标：理解本课原理并独立实现模拟AI应用组件。建议理论与示例约70–95分钟，实操及复习约25–40分钟；超时部分选学。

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

## 完整实操源码
源码目录：07-完整项目源码/Day01/main.py。Python 3.10+，标准库，无需联网或真实模型。

```python
import json
from copy import deepcopy

def add_message(messages, role, content):
    if role not in ("system", "user", "assistant"):
        raise ValueError("非法角色")
    if not isinstance(content, str) or not content.strip():
        raise ValueError("空消息")
    messages.append({"role": role, "content": content})

def recent(messages, limit):
    if limit <= 0:
        raise ValueError("limit必须为正")
    return deepcopy(messages[-limit:])

def build_request(messages, model="local-model"):
    return json.dumps({"model": model, "messages": recent(messages, 4)},
                      ensure_ascii=False)

if __name__ == "__main__":
    history = []
    add_message(history, "user", "平面度如何检测？")
    add_message(history, "assistant", "请提供模拟检测规程。")
    snapshot = recent(history, 1)
    snapshot[0]["content"] = "修改"
    assert history[-1]["content"] != "修改"
    assert len(json.loads(build_request(history))["messages"]) == 2
    print(build_request(history))
```

运行：`python main.py`。断言通过且无未处理异常为基本验收；先自行实现再对照。

## 常见错误
ModuleNotFoundError：检查解释器与python -m pip；TypeError：检查类型而非强行转换；空列表切片合法但[-0:]返回全部，因此显式验证limit。

## 练习与参考答案
1. 计算测量列表 [0.01,0.02,0.03] 的平均值。答案：sum(values)/len(values)，空列表需单独处理。
2. 统计消息角色。答案：使用 collections.Counter(m["role"] for m in messages)。
3. RAG检索去重并保留最高分。答案：按id建立字典，若新score更高则替换，再按score降序排列。不要用set直接存字典。

## 面试题与答案
1. **动态类型与弱类型是否相同？** 不同；Python运行时检查类型，不会自动将字符串与整数相加。
2. **list与tuple区别？** 前者可变，后者不可变；tuple仅在元素均可哈希时可作为键。
3. **is和==区别？** 身份与值；None用is。
4. **浅拷贝风险？** 嵌套可变对象仍共享。
5. **dict查找复杂度？** 平均O(1)，最坏可退化。
6. **set适合什么？** 成员检测和去重，不用于保持顺序。
7. **venv作用？** 隔离依赖及解释器入口，不隔离操作系统。
8. **JSON与Python字典区别？** JSON是文本协议，字典是内存对象；键和值类型约束不同。

## 官方资源
- https://docs.python.org/3/tutorial/introduction.html
- https://docs.python.org/3/tutorial/datastructures.html
- https://docs.python.org/3/library/copy.html
- https://docs.python.org/3/library/venv.html

## 验收清单
- [ ] 能脱离笔记解释核心概念及C++/Qt区别
- [ ] 独立编写并运行完整源码
- [ ] 修改输入验证边界及异常行为
- [ ] 完成练习并口述面试题
- [ ] 将个人疑问记录到错题目录
