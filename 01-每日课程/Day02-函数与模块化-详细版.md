---
date: 2026-12-15
day: 2
tags: [AI转岗, Python, 每日课程]
---
# Day02-函数与模块化-详细版

[[学习首页]] · [[Day01-Python基础-详细版]] · [[Day03-Python面向对象-详细版]] · [[Day02-函数模块化与检测判定]] · [[Day02-面试题]]

目标：理解本课原理并独立实现模拟AI应用组件。建议理论与示例约70–95分钟，实操及复习约25–40分钟；超时部分选学。

## 1. 控制流（20分钟）
if/elif/else通过缩进定义代码块；for遍历可迭代对象，不等于C++下标循环。enumerate返回索引和值；zip默认截断到最短序列，Python3.10+可用strict=True检测长度不一致。while用于条件驱动循环；Agent应设置最大步数防止无限调用。
## 2. 函数（25分钟）
def定义函数，return结束函数；无显式返回值时返回None。参数是对象绑定，修改可变对象可能影响调用者，重新绑定局部变量不会改变调用者绑定。*args收集位置参数为tuple，**kwargs收集关键字参数为dict；调用时*和**用于解包。
默认参数在定义时求值，避免def f(items=[])；改用None后创建列表。类型注解不自动执行运行时验证。lambda适合短表达式，如 sorted(items,key=lambda x:x["score"],reverse=True)。
## 3. 模块与工程分层（20分钟）
Python import会执行模块顶层代码，通常在同一解释器中缓存模块。if __name__ == "__main__" 保护入口；类似C++ main与库代码分离，但不需要头文件。业务判定、报告生成、UI应解耦；FastAPI将来只负责接口层。
## 4. 数值精度（15分钟）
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

## 面试题与答案
1. **return与print区别？** return交给调用者，print写标准输出。
2. **默认可变参数为何危险？** 定义时创建并跨调用共享。
3. ***args与**kwargs？** 分别收集位置与关键字参数。
4. **Python参数传递？** 对象共享语义，绑定与对象修改不同。
5. **LEGB是什么？** 局部、外层函数、全局、内置名称查找。
6. **main guard作用？** 导入时避免执行入口演示。
7. **Decimal为何使用字符串？** 避免直接引入float的二进制近似。
8. **如何防止Agent无限循环？** 限制步数、超时、终止条件及错误处理。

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
