---
day: 1
date: 2026-12-14
tags: [Python, AI转岗]
---
# Day 1 Python基础
[[学习首页]] | [[Day02-函数与模块化]]

## 学习目标（110分钟）
环境10分钟、类型15分钟、容器25分钟、复制15分钟、实战30分钟、复习15分钟。

## 环境
```powershell
python --version
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```
Linux: `source .venv/bin/activate`。虚拟环境隔离依赖。

## 核心知识
- Python 名称绑定对象，动态类型；类型注解默认不强制运行时检查。
- `list` 类似 vector/QList，有序可变；`tuple` 元素引用不可重新赋值；`dict` 类似键值映射；`set` 去重。
- `dict.get(key, default)` 避免缺失键引发 KeyError。
- `messages[-3:]` 获取最后三条消息；真实模型还需考虑 Token 预算。
- [[引用与拷贝]]：赋值共享对象，浅拷贝仅复制外层，深拷贝递归复制普通可变容器。

## 实战：消息管理器
```python
import json
messages = [{"role": "system", "content": "你是一名工业检测助手"}]

def add_message(role: str, content: str) -> None:
    if role not in {"system", "user", "assistant"}:
        raise ValueError("不支持的消息角色")
    if not content.strip():
        raise ValueError("消息不能为空")
    messages.append({"role": role, "content": content})

def get_user_questions() -> list:
    return [m["content"] for m in messages if m["role"] == "user"]

def get_recent_messages(limit: int = 4) -> list:
    if limit <= 0:
        raise ValueError("数量必须大于0")
    system = [m for m in messages if m["role"] == "system"]
    chat = [m for m in messages if m["role"] != "system"]
    return system + chat[-limit:]

def build_request(model: str) -> dict:
    return {"model": model, "messages": get_recent_messages(), "stream": True}

add_message("user", "什么是平面度？")
add_message("assistant", "平面度用于评价表面的形状误差。")
add_message("user", "如何判断平面度是否合格？")
add_message("assistant", "比较测量结果与公差限值。")
print(get_user_questions())
print(json.dumps(build_request("qwen"), ensure_ascii=False, indent=4))
```
教学原型：全局列表仅适合单会话，无并发隔离或真实模型调用。

## 练习与答案
1. 测量值 `[0.021,0.018,0.025,0.032,0.019]`，公差0.025。求统计量。答案：最大0.032，最小0.018，平均0.023，合格4次，合格率80%。
2. 统计消息角色：`counts[role] = counts.get(role, 0) + 1`。
3. 检索结果按ID去重，保留最高分：用字典记录每个ID的最佳结果，再用 `sorted(best.values(), key=lambda x: x['score'], reverse=True)` 排序。

## 验收
- [ ] 创建虚拟环境
- [ ] 掌握四类容器与嵌套读取
- [ ] 解释三种复制方式
- [ ] 独立完成消息管理器和三道练习
- [ ] 复习 [[Python面试题]] Day 1

## 官方资料
- [数据结构](https://docs.python.org/zh-cn/3/tutorial/datastructures.html)
- [copy](https://docs.python.org/zh-cn/3/library/copy.html)
- [venv](https://docs.python.org/zh-cn/3/tutorial/venv.html)
- [JSON](https://docs.python.org/zh-cn/3/library/json.html)
