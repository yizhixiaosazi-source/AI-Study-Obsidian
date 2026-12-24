---
date: 2026-12-24
day: 11
tags: [Python, Function, Testing, 工业检测, AI应用开发]
---
# Python 函数与返回值
[[学习首页]] · [[Day10课程索引]] · [[Day11课程索引]] · [[Day11-Python函数封装与合格判定]] · [[Day11-Python函数与返回值]] · [[Day11-边界值与浮点精度]] · [[Day11-面试题]]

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


### 6.4 纯函数与模块化设计

今天的 `is_qualified()` 接近典型的纯函数：

相同的输入会得到相同的结果，并且不会修改数据库、写入文件或操作设备。

这样的设计具有易测试、易复用、易维护的特点。

未来 Agent 调用工业检测工具时，也应尽量将计算逻辑和具有外部副作用的操作分开。

---


