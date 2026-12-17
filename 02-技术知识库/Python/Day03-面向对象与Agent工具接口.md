---
tags: [Python, 技术知识点]
---
# 面向对象与Agent工具接口

[[Day03-Python面向对象-详细版]] · [[Day03-面试题]] · [[学习首页]]

## 1. 类与实例（25分钟）
self类似C++ this，但显式出现在实例方法定义中；调用obj.method()时Python自动绑定实例。__new__负责创建对象，__init__负责初始化。实例属性通常在__init__赋值，类属性由实例共享；可变类属性容易造成跨会话污染。
单下划线是非公开约定，双下划线触发名称改写而非安全隔离。@property提供属性式访问，可只读；Qt Q_PROPERTY还涉及元对象系统，不能完全等同。
## 2. 方法和继承（25分钟）
实例方法接受self，classmethod接受cls（适合替代构造器），staticmethod不自动绑定实例或类。super()按MRO查找下一个实现，不一定是直接父类；多继承需协作式调用。
ABC与abstractmethod可限制未实现抽象方法的子类实例化，近似C++纯虚函数。鸭子类型关注对象是否提供所需行为；类型注解可配合Protocol静态检查。
## 3. 组合与依赖注入（20分钟）
InspectionAssistant持有Session和Tool，而不是继承二者；外部注入工具使业务层能切换判定策略和测试替身。C++可用接口指针或引用实现，Python无需显式虚函数声明。Agent工具未来可由统一run接口包装，模型输出不能直接当成可信参数。

## 排错
TypeError missing self：检查方法签名和调用方式；AttributeError：检查初始化；多个会话共享消息：检查是否把列表定义成类属性。

## 官方参考
https://docs.python.org/3/tutorial/classes.html

https://docs.python.org/3/library/abc.html

https://docs.python.org/3/library/functions.html#property
