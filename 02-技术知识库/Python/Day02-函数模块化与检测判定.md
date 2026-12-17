---
tags: [Python, 技术知识点]
---
# 函数模块化与检测判定

[[Day02-函数与模块化]] · [[Day02-面试题]] · [[学习首页]]

## 1. 控制流（20分钟）
if/elif/else通过缩进定义代码块；for遍历可迭代对象，不等于C++下标循环。enumerate返回索引和值；zip默认截断到最短序列，Python3.10+可用strict=True检测长度不一致。while用于条件驱动循环；Agent应设置最大步数防止无限调用。
## 2. 函数（25分钟）
def定义函数，return结束函数；无显式返回值时返回None。参数是对象绑定，修改可变对象可能影响调用者，重新绑定局部变量不会改变调用者绑定。*args收集位置参数为tuple，**kwargs收集关键字参数为dict；调用时*和**用于解包。
默认参数在定义时求值，避免def f(items=[])；改用None后创建列表。类型注解不自动执行运行时验证。lambda适合短表达式，如 sorted(items,key=lambda x:x["score"],reverse=True)。
## 3. 模块与工程分层（20分钟）
Python import会执行模块顶层代码，通常在同一解释器中缓存模块。if __name__ == "__main__" 保护入口；类似C++ main与库代码分离，但不需要头文件。业务判定、报告生成、UI应解耦；FastAPI将来只负责接口层。
## 4. 数值精度（15分钟）
浮点0.1+0.2不精确；模拟公差比较用Decimal(str(value))避免直接从float构造带入二进制误差。实际测量仍需按规程考虑有效位数、测量不确定度和判定规则，本例仅演示上限比较。

## 排错
IndentationError：统一四空格；UnboundLocalError：函数内赋值导致局部绑定；Decimal InvalidOperation：在输入边界捕获并报告非法数据。

## 官方参考
https://docs.python.org/3/tutorial/controlflow.html

https://docs.python.org/3/tutorial/modules.html

https://docs.python.org/3/library/decimal.html


## 基础学习顺序
先阅读 [[Day02-函数与模块化]] 的基础精讲并运行最小示例，再结合本页复习工程原理；最后完成 [[Day02-面试题]]。
