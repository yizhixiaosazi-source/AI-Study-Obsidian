---
date: 2026-12-15
day: 2
tags: [AI转岗, Python, 每日课程]
---
# Day02-函数与模块化

[[学习首页]] · [[Day01-Python基础]] · [[Day03-Python面向对象]] · [[Day02-函数模块化与检测判定]] · [[Day02-面试题]]

目标：从零掌握基础语法，并能解释它在AI开发中的用途。必学约90–120分钟，后续实战或进阶阅读可拆分为选学。

## 基础精讲：让程序从顺序执行变成可复用逻辑

## 1. 条件语句与缩进（15分钟）

```python
value = 0.021
tolerance = 0.025
if value <= tolerance:
    print("合格")
else:
    print("不合格")
print("检测结束")
```

冒号引出代码块，通常缩进四个空格；最后一行退出 if。C++ 用花括号，Python 用缩进。elif 表示前面条件均不成立时再判断。and/or 短路，not 取反。不要用 = 代替 ==。可以写 0 <= value <= tolerance。

```python
score = 0
if score is None:
    print("缺失")
elif score == 0:
    print("有效的零分")
```

None 代表缺失，而 0 是有效数值。if not score 无法区分两者。Python 条件表达式为 "合格" if passed else "不合格"，不是 C++ 的 ?:。

## 2. for、while 和循环控制（20分钟）

```python
values = [0.021, 0.032, 0.015]
for i, v in enumerate(values, start=1):
    if v > 0.025:
        print(i, "超差")
        continue
    print(i, "合格")
for i in range(1, 5):
    print(i)  # 1,2,3,4
```

range(start, stop, step) 不含 stop；enumerate 返回索引和元素。break 退出最近一层循环，continue 跳过当前轮。遍历字典用 for key,value in data.items()。zip 配对多个序列，Python3.10+可用 strict=True 避免长度不一致被截断。不要一边遍历列表一边删除其中元素，改为生成新列表。

```python
step = 0
while step < 3:
    step += 1
    print("工具尝试", step)
```

真实 Agent 除步数上限还需要超时、失败处理与明确结束条件。

## 3. 函数定义、调用和返回（20分钟）

```python
def is_passed(value, tolerance=0.025):
    return value <= tolerance

result = is_passed(0.021)
print(result)                        # True
print(is_passed(tolerance=0.02, value=0.03))  # False
```

def 后是函数名，括号内为形参；调用时提供实参。默认值允许省略对应参数，关键字参数可显式指定含义。return 把结果交给调用者，而 print 只输出。没有 return 时返回 None。Python 允许返回多个值，实际是元组打包。

```python
def stats(a, b):
    return min(a,b), max(a,b)
low, high = stats(2, 5)
```

类型注解 def f(x: float) -> bool 帮助 IDE 和阅读，不自动验证运行时输入。

## 4. 参数收集、作用域和推导式（20分钟）

```python
def total(*values):
    return sum(values)
print(total(1, 2, 3))       # 6
data = [1, 2, 3]
print(total(*data))         # 解包

def make_config(**options):
    return options
print(make_config(model="demo", stream=True))
```

*args 收集位置参数为元组，**kwargs 收集关键字参数为字典；调用处的星号是解包。局部变量在函数内绑定，避免用 global 管理会话。可变默认参数只在函数定义时创建一次：

```python
def add(text, history=None):
    if history is None:
        history = []
    history.append(text)
    return history
```

列表推导式等价于循环加 append，例如 [v for v in values if v <= 0.025]。lambda 是匿名单表达式函数，sorted(records,key=lambda r:r["score"],reverse=True) 中 key 决定排序依据。复杂逻辑优先使用具名函数。

## 5. 模块、包和导入（10分钟）

在同一目录新建 calc.py，内容为 def add(a,b): return a+b；main.py 写 from calc import add，再 print(add(1,2))。运行 python main.py 输出3。import calc 则使用 calc.add。包通常是包含 __init__.py 的目录（命名空间包例外）。避免将文件命名为 json.py、decimal.py 等标准库名称。

if __name__ == "__main__": 用于区分直接运行和被导入。工程上把计算、报告、入口分别封装，未来FastAPI与Qt只消费接口。实战目录内的 main.py 是单文件演示，独立完成后尝试拆成三个模块。

---

## 进阶复习与工程原理（选学）

### 1. 控制流（20分钟）
if/elif/else通过缩进定义代码块；for遍历可迭代对象，不等于C++下标循环。enumerate返回索引和值；zip默认截断到最短序列，Python3.10+可用strict=True检测长度不一致。while用于条件驱动循环；Agent应设置最大步数防止无限调用。
### 2. 函数（25分钟）
def定义函数，return结束函数；无显式返回值时返回None。参数是对象绑定，修改可变对象可能影响调用者，重新绑定局部变量不会改变调用者绑定。*args收集位置参数为tuple，**kwargs收集关键字参数为dict；调用时*和**用于解包。
默认参数在定义时求值，避免def f(items=[])；改用None后创建列表。类型注解不自动执行运行时验证。lambda适合短表达式，如 sorted(items,key=lambda x:x["score"],reverse=True)。
### 3. 模块与工程分层（20分钟）
Python import会执行模块顶层代码，通常在同一解释器中缓存模块。if __name__ == "__main__" 保护入口；类似C++ main与库代码分离，但不需要头文件。业务判定、报告生成、UI应解耦；FastAPI将来只负责接口层。
### 4. 数值精度（15分钟）
浮点0.1+0.2不精确；模拟公差比较用Decimal(str(value))避免直接从float构造带入二进制误差。实际测量仍需按规程考虑有效位数、测量不确定度和判定规则，本例仅演示上限比较。

## 完整实操源码
源码目录：07-完整项目源码/Day02/main.py。Python 3.10+，标准库，无需联网或真实模型。

```python
from decimal import Decimal

def check_measurement(name, value, tolerance):
    v, t = Decimal(str(value)), Decimal(str(tolerance))
    if not v.is_finite() or not t.is_finite() or min(v, t) < 0:
        raise ValueError("非法测量数据")
    return {"name": name, "value": str(v), "tolerance": str(t),
            "margin": str(t-v), "passed": v <= t}

def check_batch(items):
    return [check_measurement(**item) for item in items]

def summarize(results):
    total = len(results)
    passed = sum(r["passed"] for r in results)
    return {"total": total, "passed": passed, "failed": total-passed,
            "pass_rate": passed/total if total else None,
            "overall_passed": bool(total) and passed == total}

def generate_report(results):
    lines = [f'{r["name"]}: {"合格" if r["passed"] else "不合格"}'
             for r in results]
    return "\n".join(lines + [str(summarize(results))])

if __name__ == "__main__":
    items = [{"name":"平面度","value":"0.021","tolerance":"0.025"},
             {"name":"圆度","value":"0.032","tolerance":"0.030"},
             {"name":"直线度","value":"0.015","tolerance":"0.020"}]
    results = check_batch(items)
    assert summarize(results)["passed"] == 2
    assert check_measurement("边界", "0.025", "0.025")["passed"]
    assert not summarize([])["overall_passed"]
    print(generate_report(results))
```

运行：`python main.py`。断言通过且无未处理异常为基本验收；先自行实现再对照。

## 常见错误
IndentationError：统一四空格；UnboundLocalError：函数内赋值导致局部绑定；Decimal InvalidOperation：在输入边界捕获并报告非法数据。

## 练习与参考答案
1. 写 stats(*values)。答案：返回 min/max/sum(values)/len(values)，空输入raise ValueError。
2. 写 build_request(model, **kwargs)。答案：return {"model": model, **kwargs}；注意调用者可传入不受支持字段，应白名单校验。
3. 检索过滤：sorted((r for r in results if r["score"] >= threshold), key=lambda r:r["score"], reverse=True)[:top_k]；先验证top_k非负。
4. 将源码拆成inspection.py、report.py、main.py，main导入函数；确保import inspection不执行演示。

## 场景面试与复盘
请完成 [[Day02-面试题]] 中10道场景题，先答再看解析。

## 官方资源
- https://docs.python.org/3/tutorial/controlflow.html
- https://docs.python.org/3/tutorial/modules.html
- https://docs.python.org/3/library/decimal.html

## 验收清单
- [ ] 能脱离笔记解释核心概念及C++/Qt区别
- [ ] 独立编写并运行完整源码
- [ ] 修改输入验证边界及异常行为
- [ ] 完成练习并口述面试题
- [ ] 将个人疑问记录到错题目录
