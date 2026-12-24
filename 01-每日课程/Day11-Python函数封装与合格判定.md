---
date: 2026-12-24
day: 11
tags: [Python, Function, Testing, 工业检测, AI应用开发]
---
# Day11｜Python 函数封装与工业检测合格判定

2026年12月24日 · 星期四

第一阶段：Python 与 FastAPI

**11 / 90 天**

课程进度 12.2%，不代表实际学习完成率。

> 本文根据当天推送的课程补归档，原始源码与测试保持不变；不可读取的交互练习另行标注新编。本次只涉及合成教学数据。

## 一、今日必做任务

今天不增加新的第三方库，只学习如何将工业检测的合格判定逻辑封装为一个独立 Python 函数。

### 今晚学习安排

40分钟

---

- [ ] 理解函数定义与调用
- [ ] 理解布尔返回值和闭区间判断
- [ ] 运行 main.py
- [ ] 解释输入校验和业务判定的区别

**忙碌版（21:40–22:00）：** 复制下面的最小代码，运行后将检测值分别修改为9.95、10.05、10.06，观察结果即可。

```python
def is_qualified(value, lower, upper):
    return lower <= value <= upper

print(is_qualified(9.95, 9.95, 10.05))
print(is_qualified(10.05, 9.95, 10.05))
print(is_qualified(10.06, 9.95, 10.05))
```

预期输出：

```text
True
True
False
```

晨间只阅读，晚上再动手。不要求补做昨天的练习。

---

## 二、前置知识复习

前两天学习了 FastAPI 请求体和 Pydantic 数据校验。

假设某个模拟检测设备的量程是0～100 mm，而产品的合格范围是9.95～10.05 mm。

| 检测值 | 数据校验 | 业务判定 |
|--------|--------|--------|
| \-1 | 不通过 | 不执行 |
| 9.94 | 通过 | 不合格 |
| 9.95 | 通过 | 合格 |
| 10.00 | 通过 | 合格 |
| 10.05 | 通过 | 合格 |
| 10.06 | 通过 | 不合格 |
| 101 | 不通过 | 不执行 |

昨天解决的是数据能不能被接收，今天解决的是数据接收以后如何处理。

## 三、基础精讲

### 3.1 什么是函数封装？

函数（Function）是将一段具有独立功能的代码组织起来，使它能够被重复调用。

例如，在轮廓仪软件中，圆度计算、直线拟合、粗糙度评定和合格判定，都可以分别封装成独立函数。

Python 中使用 `def` 定义函数。

```python
def add(a, b):
    result = a + b
    return result

number = add(3, 5)
print(number)
```

输出：

```text
8
```

| 语法 | 含义 |
|--------|--------|
| `def` | 定义函数的关键字 |
| `add` | 函数名称 |
| `(a, b)` | 函数接收的参数 |
| `:` | 表示下面开始函数代码块 |
| 四个空格 | Python 缩进，表示代码属于函数 |
| `return` | 结束当前函数并返回结果 |
| `add(3, 5)` | 调用函数，传入实际参数 |

Python 不使用 C++ 中的大括号划分函数体，而是通过缩进表示代码层级。

### 3.2 形参与实参

```python
def is_qualified(value, lower, upper):
    return lower <= value <= upper

result = is_qualified(10.02, 9.95, 10.05)
```

形参相当于函数预留的输入位置，实参是调用时提供的实际数据。

也可以使用关键字参数调用：

```python
result = is_qualified(
    value=10.02,
    lower=9.95,
    upper=10.05
)
```

这样在阅读代码时，不容易把检测值、上限和下限弄混。

### 3.3 布尔类型 bool

布尔类型只有两个值：

- `True`：真，表示条件成立。
- `False`：假，表示条件不成立。

```python
print(10 > 5)
print(10 < 5)
print(10 == 10)
```

输出：

```text
True
False
True
```

注意 Python 的 `True` 和 `False` 首字母必须大写，而 C++ 使用 `true` 和 `false`。

### 3.4 条件判断 if、elif、else

完整写法：

```python
def is_qualified(value, lower, upper):
    if value < lower:
        return False
    elif value > upper:
        return False
    else:
        return True
```

`if` 表示如果，`elif` 表示前面的条件不成立时继续判断，`else` 表示其他情况。

```svg
<svg viewBox="0 0 340 265" width="100%" xmlns="http://www.w3.org/2000/svg"><rect x="100" y="5" width="140" height="30" rx="15" fill="#64748b" fill-opacity=".1" stroke="#94a3b8" /><text x="170" y="24" text-anchor="middle" font-size="12" fill="currentColor">输入检测值</text><path d="M170 35 V49" stroke="currentColor" opacity=".5" /><path d="M170 50 L257 89 L170 128 L83 89 Z" fill="#64748b" fill-opacity=".1" stroke="#94a3b8" /><text x="170" y="93" text-anchor="middle" font-size="12" fill="currentColor">小于下限？</text><path d="M257 89 H291 V216 M170 128 V143" stroke="currentColor" opacity=".5" fill="none" /><text x="273" y="81" font-size="11" fill="currentColor">是</text><text x="180" y="139" font-size="11" fill="currentColor">否</text><path d="M170 145 L257 180 L170 215 L83 180 Z" fill="#64748b" fill-opacity=".1" stroke="#94a3b8" /><text x="170" y="184" text-anchor="middle" font-size="12" fill="currentColor">大于上限？</text><path d="M257 180 H291 M170 215 V228" stroke="currentColor" opacity=".5" fill="none" /><text x="270" y="173" font-size="11" fill="currentColor">是</text><text x="180" y="225" font-size="11" fill="currentColor">否</text><rect x="112" y="230" width="116" height="29" rx="5" fill="#16a34a" fill-opacity=".12" stroke="#16a34a" /><text x="170" y="248" text-anchor="middle" font-size="12" fill="currentColor">返回 True</text><rect x="246" y="218" width="90" height="29" rx="5" fill="#dc2626" fill-opacity=".1" stroke="#dc2626" /><text x="291" y="236" text-anchor="middle" font-size="11" fill="currentColor">返回 False</text></svg>
```

也可以简化成：

```python
def is_qualified(value, lower, upper):
    return lower <= value <= upper
```

这是 Python 的**链式比较**，等价于：

```python
return lower <= value and value <= upper
```

其中 `and` 对应 C++ 的 `&&`。

注意，不能将 Python 的链式比较直接复制到 C++ 中使用。

### 3.5 类型注解与返回值注解

更规范的函数写法：

```python
def is_qualified(
    value: float,
    lower: float,
    upper: float
) -> bool:
    return lower <= value <= upper
```

`value: float` 表示期望参数为浮点数，`-> bool` 表示期望返回布尔值。

这些注解有助于代码阅读、IDE 提示和静态检查，但普通 Python 函数不会仅凭类型注解自动执行运行时类型校验。

### 3.6 什么是边界值测试？

边界值测试是指重点验证允许范围的边缘以及边缘附近的数据。

模拟公差：10.00 ± 0.05 mm。可依次运行 9.90、9.95、10.00、10.05、10.10，验证闭区间判定。这里使用合成示例，不是真实检测结果。

---

## 四、独立项目：工业检测合格判定模块

### 4.1 项目目录

```text
Day11/
├── measurement.py
├── main.py
├── test_measurement.py
└── requirements.txt
```

今天必做前两个文件即可，测试框架属于选学。

### 4.2 measurement.py

```python
import math

def is_qualified(
    value: float,
    lower: float,
    upper: float
) -> bool:
    """判断检测值是否在允许范围内。"""

    if not all(
        math.isfinite(x)
        for x in (value, lower, upper)
    ):
        raise ValueError("检测参数必须为有限数值")

    if lower > upper:
        raise ValueError("下限不能大于上限")

    return lower <= value <= upper
```

新增知识点解释：

| 代码 | 作用 |
|--------|--------|
| `import math` | 导入 Python 标准数学模块 |
| `"""..."""` | 函数文档字符串 |
| `math.isfinite(x)` | 判断是否为有限数值 |
| `(value, lower, upper)` | 元组，包含三个参数 |
| `for x in ...` | 依次处理每个元素 |
| `all(...)` | 判断所有条件是否成立 |
| `not` | 逻辑取反 |
| `raise` | 主动抛出异常 |
| `ValueError` | 参数值不合理时使用的异常类型 |

`math` 是 Python 标准库，不需要额外使用 pip 安装。

这里使用生成器表达式配合 `all()` 检查三个参数。如果暂时看不懂，也可以写成三个独立的 `math.isfinite()` 判断。

### 4.3 main.py

```python
from measurement import is_qualified

def main():
    lower = 9.95
    upper = 10.05

    values = [
        9.94,
        9.95,
        10.00,
        10.05,
        10.06
    ]

    for value in values:

        qualified = is_qualified(
            value,
            lower,
            upper
        )

        result = "合格" if qualified else "不合格"

        print(f"{value:.2f} mm：{result}")

if __name__ == "__main__":
    main()
```

### 4.4 逐行理解新增语法

**模块导入**

```python
from measurement import is_qualified
```

表示从同目录下的 `measurement.py` 文件导入指定函数。

类似于 C++ 中通过头文件获取函数声明并使用函数，但 Python 的模块加载机制与 C++ 编译链接机制不同。

**列表与循环**

```python
values = [9.94, 9.95, 10.00]

for value in values:
    print(value)
```

- [ ] 表示列表，for 循环依次取出列表中的元素。

**条件表达式**

```python
result = "合格" if qualified else "不合格"
```

类似于 C++ 的三目运算符：

```cpp
QString result = qualified ? "合格" : "不合格";
```

**格式化字符串**

```python
print(f"{value:.2f} mm：{result}")
```

`f` 表示格式化字符串，花括号中可以嵌入变量，`.2f` 表示以两位小数显示浮点数。

注意，显示两位小数并不会改变原始浮点数的值。

**程序入口**

```python
if __name__ == "__main__":
    main()
```

当直接运行当前文件时，Python 会将 `__name__` 设置为 `"__main__"`，因此执行 `main()`。当其他模块导入该文件时，这部分通常不会执行。

### 4.5 运行项目

Windows：

```bash
python main.py
```

银河麒麟 Linux：

```bash
python3 main.py
```

预期输出：

```text
9.94 mm：不合格
9.95 mm：合格
10.00 mm：合格
10.05 mm：合格
10.06 mm：不合格
```

今天能够得到这些结果，就可以结束必做学习。

---

## 五、这项技术在 AI 开发中的实际用途

未来开发企业知识库和 Agent 时，你会编写大量类似的独立函数。

| 函数示例 | 用途 |
|--------|--------|
| `is_qualified()` | 工业检测结果判定 |
| `validate_question()` | 检查用户输入 |
| `split_document()` | 文档切分 |
| `calculate_similarity()` | 计算文本相似度 |
| `retrieve_documents()` | 检索相关文档 |
| `call_llm()` | 调用大模型 |
| `check_permission()` | 检查用户权限 |
| `evaluate_answer()` | 评估模型回答 |

今天学习的是绿色标记的业务逻辑层，周末将与 FastAPI 接口串联。

特别是在工业检测领域，不能让大模型随意决定产品是否合格。应该由经过验证的确定性算法完成判定，大模型可以负责解释结果、查询规程和辅助生成报告。

这也是你原有 C++/Qt 工业软件开发经验能够迁移到 AI 应用开发中的地方。

---

## 六、完整知识库扩展内容（全部选学）

以下内容用于长期积累，不占用今晚40分钟的必做时间。

### 6.1 C++ 与 Python 语法对照

| 知识点 | C++ | Python |
|--------|--------|--------|
| 函数定义 | `bool func(...)` | `def func(...) -> bool:` |
| 布尔值 | `true / false` | `True / False` |
| 逻辑与 | `&&` | `and` |
| 逻辑或 | `\\|\\|` | `or` |
| 逻辑非 | `!` | `not` |
| 条件分支 | `else if` | `elif` |
| 代码块 | 大括号 | 缩进 |
| 抛出异常 | `throw` | `raise` |
| 空值 | `nullptr` 等 | `None` |
| 参数类型 | 静态类型 | 动态类型，可添加注解 |

### 6.2 默认参数

```python
def is_qualified(
    value: float,
    lower: float = 9.95,
    upper: float = 10.05
) -> bool:
    return lower <= value <= upper

print(is_qualified(10.02))
print(is_qualified(20.01, 19.95, 20.05))
```

两个结果都是 `True`。

不过在实际工业软件中，不建议将所有产品的公差硬编码成默认参数。应该根据对应的产品规格、配置文件或检测规程获取。

### 6.3 浮点数精度问题

Python 的 `float` 通常与 C++ 的 `double` 一样采用双精度二进制浮点数表示。

```python
print(0.1 + 0.2)
print(0.1 + 0.2 == 0.3)
```

预期输出：

```text
0.30000000000000004
False
```

精密检测场景需要格外注意这一点。

可以使用标准库中的 `Decimal` 进行十进制运算：

```python
from decimal import Decimal

value = Decimal("0.1") + Decimal("0.2")

print(value)
print(value == Decimal("0.3"))
```

输出：

```text
0.3
True
```

建议从原始十进制字符串构造 `Decimal`，而不是先转成浮点数再构造。

实际计量软件还需要遵循规定的测量精度、修约规则和测量不确定度要求，不能简单地通过增加一个任意误差值来放宽合格范围。

### 6.4 纯函数与模块化设计

今天的 `is_qualified()` 接近典型的纯函数：

相同的输入会得到相同的结果，并且不会修改数据库、写入文件或操作设备。

这样的设计具有易测试、易复用、易维护的特点。

未来 Agent 调用工业检测工具时，也应尽量将计算逻辑和具有外部副作用的操作分开。

---

## 七、自动化测试（选学）

### test\_measurement.py

```python
import pytest

from measurement import is_qualified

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
def test_boundary(value, expected):

    assert is_qualified(
        value, 9.95, 10.05
    ) == expected

def test_invalid_limits():

    with pytest.raises(ValueError):
        is_qualified(10.00, 10.05, 9.95)

@pytest.mark.parametrize(
    "value",
    [
        float("nan"),
        float("inf"),
        float("-inf")
    ]
)
def test_non_finite(value):

    with pytest.raises(ValueError):
        is_qualified(value, 9.95, 10.05)
```

`requirements.txt`：

```text
pytest>=8,<10
```

安装并执行：

```bash
python -m pip install -r requirements.txt
python -m pytest -q
```

预期结果：

```text
9 passed
```

其中 `parametrize` 是参数化测试，可以使用同一个测试函数验证多组数据；`pytest.raises()` 用于验证指定异常是否被正确抛出。

补归档验证：main.py 输出符合预期；本环境未安装 pytest，直接调用同一函数，以原测试的 5 组边界、1 组反向区间和 3 组非有限值进行等价断言，9 组全部通过。未运行 pytest 命令。

## 八、分层练习与详细答案

> 以下练习为补归档时新编，原消息的交互题正文未能读取。仅用模拟数据。

1. **基础：** 写一个有返回值注解的 `is_positive(value: float) -> bool`。参考答案：`return value > 0`；零不满足条件。
2. **边界：** 9.95、10.05、10.06 在闭区间 [9.95, 10.05] 的判断结果？答案：True、True、False；边界包含在范围内。
3. **异常：** 如果下限大于上限或数据为 NaN，应返回 False 吗？答案：应抛出 ValueError，区别规格配置错误与正常的不合格结果。
4. **应用：** 量程 0～100 mm，规格 9.95～10.05 mm，输入 120、9.94、10.02 分别如何处理？答案：120 输入校验失败；9.94 合法但不合格；10.02 合法且合格。

## 九、常见错误

| 错误现象 | 原因及解决方法 |
|--------|--------|
| `IndentationError` | 缩进错误，统一使用4个空格 |
| `SyntaxError` | 检查冒号、括号和关键字 |
| `NameError` | 变量或函数未定义 |
| `TypeError` | 参数类型不适合当前运算 |
| `ModuleNotFoundError` | 检查模块路径和运行目录 |
| 函数返回 `None` | 检查是否遗漏 return |
| 边界值被判不合格 | 检查比较符号及浮点精度 |
| `ValueError` | 检查上下限及输入数值 |
| 运行后没有输出 | 检查是否调用函数或 print |

---

## 十、AI 转岗场景面试题

原消息中的交互面试题正文未能读取；补归档新编 12 道场景面试题及解析见 [[Day11-面试题]]。仅供选学，不是真实企业题库。

## 十一、官方学习资源

| 官方文档 | 学习内容 |
|--------|--------|
| [Python 流程控制](https://docs.python.org/zh-cn/3/tutorial/controlflow.html) | 函数、条件判断、循环 |
| [Python 错误与异常](https://docs.python.org/zh-cn/3/tutorial/errors.html) | raise、异常处理 |
| [Python 浮点数运算](https://docs.python.org/zh-cn/3/tutorial/floatingpoint.html) | 浮点数精度 |
| [Python Decimal](https://docs.python.org/zh-cn/3/library/decimal.html) | 十进制运算 |
| [Pytest 参数化测试](https://docs.pytest.org/en/stable/how-to/parametrize.html) | 批量测试 |

## 十二、Obsidian 归档

[[学习首页]] · [[Day10课程索引]] · [[Day11课程索引]] · [[Day11-Python函数封装与合格判定]] · [[Day11-Python函数与返回值]] · [[Day11-边界值与浮点精度]] · [[Day11-面试题]]

从 [[Day11课程索引]] 打开源码与测试。GitHub 文件的回读结果以实际仓库为准，本地 Obsidian 同步未验证。

## 十三、今日总结与验收

---

必做知识验收：能独立定义函数、调用函数、判断边界并解释校验与业务的区别。

**今日核心记忆：数据校验负责判断输入是否合法，业务函数负责计算和判定，FastAPI 负责对外提供接口。**

明天是周五，Day12 只安排10分钟口述复习，不学习新框架，不增加编程任务。周末再将 FastAPI、Pydantic 和今天的合格判定函数串联成一个完整的小项目。

今晚22:10结束学习，不强制补课。
