---
day: 2
date: 2026-12-15
tags: [Python, AI转岗]
---
# Day 2 函数与模块化
[[学习首页]] | [[Day01-Python基础]]

## 学习目标（120分钟）
复习5分钟、流程控制20分钟、函数25分钟、作用域15分钟、模块20分钟、实战25分钟、验收10分钟。

## 核心知识
- `if/elif/else` 依靠缩进；`and/or/not` 对应 C++ 逻辑运算符。
- `if not value` 会将0和空容器视为假；判断缺失用 `value is None`。
- `range(1,10,2)` 产生1、3、5、7、9。
- `enumerate(docs,start=1)` 同时返回编号和元素，可用于引用编号。
- `zip(docs,scores)` 按位置配对，默认截断至最短；Python 3.10+ 可用 `strict=True`。
- Agent 的 while 循环应设置最大执行次数。
- [[函数参数与作用域]]：`*args` 收集位置参数，`**kwargs` 收集关键字参数；调用时星号用于解包。
- `sorted(results,key=lambda x:x['score'],reverse=True)` 按分数降序排序。
- [[Python模块化]]：import、模块命名空间、入口保护。

## 实战：工业检测工具
目录：day02/inspection.py、report.py、main.py。以下是课程核心实现的紧凑复习版。

### inspection.py
```python
from decimal import Decimal

def check_measurement(name: str, value: float, tolerance: float) -> dict:
    value = Decimal(str(value))
    tolerance = Decimal(str(tolerance))
    if not value.is_finite() or not tolerance.is_finite():
        raise ValueError("必须是有限数值")
    if value < 0 or tolerance < 0:
        raise ValueError("不能为负数")
    return {"name": name, "value": float(value), "tolerance": float(tolerance),
            "margin": float(tolerance-value), "passed": value <= tolerance}

def check_batch(items: list[dict]) -> list[dict]:
    return [check_measurement(**item) for item in items]

def summarize(results: list[dict]) -> dict:
    total = len(results)
    passed = sum(1 for item in results if item["passed"])
    return {"total": total, "passed_count": passed, "failed_count": total-passed,
            "pass_rate": passed/total if total else 0,
            "overall_passed": total > 0 and passed == total}
```
### report.py
```python
def generate_report(results, summary):
    lines = ["工业产品检测报告"]
    for i, item in enumerate(results, start=1):
        status = "合格" if item["passed"] else "不合格"
        lines.append(f"{i}. {item['name']}：{item['value']:.3f} mm / {item['tolerance']:.3f} mm，{status}")
    lines.append(f"合格率：{summary['pass_rate']:.2%}")
    lines.append("总体判定：" + ("合格" if summary['overall_passed'] else "未通过"))
    return "\n".join(lines)
```
### main.py
```python
from inspection import check_batch, summarize
from report import generate_report

def main():
    items = [
        {"name":"平面度", "value":0.021, "tolerance":0.025},
        {"name":"圆度", "value":0.032, "tolerance":0.030},
        {"name":"直线度", "value":0.015, "tolerance":0.020}
    ]
    results = check_batch(items)
    print(generate_report(results, summarize(results)))

if __name__ == "__main__":
    main()
```
运行 `python day02/main.py`。预期2项合格、1项不合格，合格率66.67%，总体未通过。

Decimal 避免部分二进制浮点表示问题，但不能恢复上游丢失的精度。示例为模拟上限判定，不代替实际检测标准。AI负责调度，确定性函数负责计算。

## 练习与答案
1. `calculate_statistics(*values)`：非空检查后返回 max、min、sum/len。示例0.021、0.018、0.025、0.032，平均0.024。
2. `build_request(model,messages,**kwargs)`：默认 temperature=0.7、stream=True，使用 update 覆盖，再设置 model 和 messages。
3. `filter_results(results,threshold=0.7,top_k=2)`：过滤、降序排序、切片；示例分数0.95、0.65、0.82、0.76，返回0.95和0.82对应文档。

## 验收
- [ ] 掌握流程控制、enumerate、zip
- [ ] 解释参数收集与解包、lambda
- [ ] 理解作用域及可变默认参数陷阱
- [ ] 独立运行三模块项目
- [ ] 完成三道练习
- [ ] 复习 [[Python面试题]] Day 2

## 官方资料
- [流程控制](https://docs.python.org/zh-cn/3/tutorial/controlflow.html)
- [模块](https://docs.python.org/zh-cn/3/tutorial/modules.html)
- [内置函数](https://docs.python.org/zh-cn/3/library/functions.html)
- [Decimal](https://docs.python.org/zh-cn/3/library/decimal.html)

下一课：面向对象、self、继承与方法类型（待发布）。
