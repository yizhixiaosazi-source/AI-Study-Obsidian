---
date: 2026-12-14
day: 1
tags: [AI转岗, Python, 每日课程]
---
# Day01-Python基础

[[学习首页]] · [[学习首页]] · [[Day02-函数与模块化]] · [[Day01-Python对象引用与AI消息结构]] · [[Day01-面试题]]

目标：从零掌握基础语法，并能解释它在AI开发中的用途。必学约90–120分钟，后续实战或进阶阅读可拆分为选学。

## 预备知识：从第一行 Python 开始

> [!tip] 本课定位
> 假设你从未写过 Python。C++ 经验是辅助，不要求提前掌握 Python 的函数、类、JSON 或 AI 框架。先完成基础必学，再看进阶实战。

## 1. 安装、运行和调试（10分钟）

在 PowerShell 输入 `python --version`。若找不到命令，安装 Python 3.10 或以上版本，重新打开终端；Windows 也可尝试 `py -3 --version`。在 VS Code 选择对应解释器。新建 hello.py：

```python
# 这是注释，不会被执行
print("Hello, AI!")
print(1 + 2)
```

运行 `python hello.py`，输出 Hello, AI! 和 3。不要把 PowerShell 命令写进 .py 文件。Python 文件后缀为 .py；无需像 Qt 工程那样先配置 .pro。交互式解释器输入 python 后可逐句试验，输入 exit() 退出。

## 2. 变量、基本类型和转换（20分钟）

```python
name = "平面度"         # str：字符串
count = 3               # int：整数
value = 0.021           # float：浮点数
passed = True           # bool：布尔值，首字母大写
result = None           # 暂时没有结果
print(type(value))      # <class 'float'>
print(name, count)
```

赋值号 = 将名称绑定到对象；不需要 int count 这样的声明。类型属于对象，不属于变量名。count = "3" 合法，但此时它绑定字符串，不能直接与数字相加。变量命名使用 snake_case，区分大小写，不能以数字开头，不能使用 if 等关键字。

| 运算 | 示例 | 结果 |
|---|---|---|
| 加减乘除 | 7 / 2 | 3.5，普通除法 |
| 整除 | 7 // 2 | 3（向下取整，-7//2为-4） |
| 取余 | 7 % 2 | 1 |
| 幂 | 2 ** 3 | 8 |
| 比较 | 3 == 4 | False |
| 逻辑 | True and False | False |

```python
raw = input("输入测量值：")  # 即使输入 0.021，也返回 str
value = float(raw)          # 转成浮点数
print(f"测量值：{value:.3f} mm")
```

f 字符串中大括号表示表达式，:.3f 表示三位小数显示，不会改变原始值。int("12") 得12，str(12) 得"12"，int("1.2") 报错。bool("False") 为 True，因为非空字符串为真。异常处理在 Day04 学习。浮点数不是精确十进制，判定边界 Day02 会介绍 Decimal。

## 3. 字符串与索引（10分钟）

```python
text = "  Qt Python AI  "
print(text.strip())          # 去除两端空白
print(text.strip().split())  # ['Qt', 'Python', 'AI']
print("Python".lower())      # python
print("AI" in text)          # True
print("Python"[0])           # P
print("Python"[-1])          # n
print("Python"[1:4])         # yth
print("Python".find("z"))    # -1
```

切片是左闭右开，s[a:b:c] 中 c 为步长；s[::-1] 反转字符串。字符串不可变，replace 返回新字符串。QString 与 str 都适合处理文本，但不能照搬 QString API。

## 4. 四大容器逐个学（25分钟）

```python
values = [0.021, 0.032]
values.append(0.015)
values[0] = 0.020
print(values[-1])       # 0.015
print(len(values))      # 3
print(values.pop())     # 删除并返回末尾元素
```

list 可以按下标访问；append 添加一个元素，extend 将可迭代对象展开加入；remove 按值删除，pop 按位置删除。sort 原地排序返回 None，sorted 生成新列表。

```python
point = (10, 20)
x, y = point           # 解包：x=10, y=20
single = (1,)          # 单元素元组必须有逗号
item = {"name": "平面度", "value": 0.021}
item["passed"] = True
print(item.get("unit", "mm"))
print(item.keys())
print(item.items())
tags = {"Python", "Qt", "Python"}
tags.add("AI")
print(len(tags))        # 3
```

dict 的 key 唯一，用 [] 访问不存在的键会报 KeyError；get 可以给默认值，但不能掩盖必填字段缺失。set 不保证遍历顺序，空集合用 set()，{} 是空字典。元组不允许替换自身元素，但元素可以引用可变对象。

AI 消息是「列表里放字典」：
```python
messages = [
    {"role": "user", "content": "什么是RAG？"},
    {"role": "assistant", "content": "检索增强生成"}
]
print(messages[0]["content"])
```
先取第0个字典，再按 content 取字符串。建议逐层打印 type() 来理解嵌套结构。

## 5. 小白必做实验（10分钟）

在同一解释器执行 a=[1,2]; b=a; b.append(3); print(a)，观察为什么 a 也变化。再试 b=a.copy()。遇到嵌套字典时使用 deepcopy 对照。不要把 Python 赋值理解为 C++ 默认值复制。后面的完整消息管理器含函数、异常和 JSON，今天可先运行并认识用途，Day02、Day04 会系统讲解。

---

## 进阶复习与工程原理（选学）

### 1. 环境与执行机制（15分钟）
Python 源码通常由 CPython 编译成字节码，再由解释器执行；动态类型指对象具有类型而变量名绑定对象，不意味着没有类型。C++ 通常在编译期检查静态类型。虚拟环境隔离项目依赖，不是虚拟机。
Windows：`py -3 -m venv .venv`，随后 `.\.venv\Scripts\python.exe --version`。Linux：`python3 -m venv .venv`，随后 `.venv/bin/python --version`。使用解释器的 `-m pip` 避免装错环境。本课仅需标准库。
### 2. 类型与容器（30分钟）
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
### 3. 引用与拷贝（20分钟）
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
### 4. AI场景（10分钟）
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

## 场景面试与复盘
请完成 [[Day01-面试题]] 中10道场景题，先答再看解析。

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
