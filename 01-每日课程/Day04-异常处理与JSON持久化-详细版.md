---
date: 2026-12-17
day: 4
tags: [AI转岗, Python, 每日课程]
---
# Day04-异常处理与JSON持久化-详细版

[[学习首页]] · [[Day03-Python面向对象-详细版]] · [[Day04-异常处理与原子持久化]] · [[Day04-面试题]]

目标：理解本课原理并独立实现模拟AI应用组件。建议理论与示例约70–95分钟，实操及复习约25–40分钟；超时部分选学。

## 1. 异常处理（25分钟）
try包裹可能失败的操作，except捕获特定异常，else仅在try无异常时执行，finally用于清理。raise主动抛出；raise ... from exc保留原因。不要用裸except吞掉错误。C++异常与Python异常均可传播；Qt常用返回值和errorString报告I/O失败。
## 2. 文件与路径（20分钟）
with自动调用上下文管理器清理资源，近似RAII作用域管理；open指定encoding="utf-8"，避免Windows与Linux默认编码差异。pathlib.Path近似QDir/QFileInfo组合，使用/拼接路径。用户输入不可直接当文件路径，生产环境应限制在指定目录。
## 3. JSON（20分钟）
dump/load操作文件对象，dumps/loads操作字符串。ensure_ascii=False保留中文可读性，indent便于调试。JSON解析成功不代表结构正确；必须验证字段、类型和角色。Decimal、datetime需显式转换。禁止使用eval解析外部JSON。
## 4. 原子写入（20分钟）
直接覆盖文件可能在写入中断时留下半截JSON。先在同一目录写临时文件，再os.replace替换，类似Qt QSaveFile。原子替换不等于多进程锁或断电绝对持久；并发写入仍需协调。文件不存在与文件损坏应区别处理，损坏时不能静默重置。
## 5. AI工程用途（10分钟）
会话持久化使程序重启后恢复历史，但不等于模型拥有长期记忆；应用仍要选择上下文。生产系统可迁移SQLite，后续加入用户隔离、日志脱敏和权限控制。

## 完整实操源码
源码目录：07-完整项目源码/Day04/main.py。Python 3.10+，标准库，无需联网或真实模型。

```python
import json
import os
import tempfile
from pathlib import Path

class ChatSession:
    def __init__(self, session_id):
        if not isinstance(session_id, str) or not session_id.strip():
            raise ValueError("非法会话ID")
        self.session_id = session_id
        self.messages = []
    def add(self, role, content):
        if role not in ("user", "assistant", "system"):
            raise ValueError("非法角色")
        if not isinstance(content, str) or not content.strip():
            raise ValueError("非法内容")
        self.messages.append({"role": role, "content": content})
    def save(self, path):
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = None
        try:
            with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8",
                    dir=path.parent, delete=False) as f:
                tmp = Path(f.name)
                json.dump({"version":1, "session_id":self.session_id,
                           "messages":self.messages}, f,
                          ensure_ascii=False, indent=2, allow_nan=False)
                f.flush()
                os.fsync(f.fileno())
            os.replace(tmp, path)
        finally:
            if tmp is not None and tmp.exists():
                tmp.unlink()
    @classmethod
    def load(cls, path):
        with Path(path).open(encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, dict) or data.get("version") != 1:
            raise ValueError("不支持的会话格式")
        if not isinstance(data.get("messages"), list):
            raise ValueError("messages必须为列表")
        session = cls(data.get("session_id"))
        for item in data["messages"]:
            if not isinstance(item, dict):
                raise ValueError("非法消息结构")
            session.add(item.get("role"), item.get("content"))
        return session

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / "session.json"
        session = ChatSession("demo")
        session.add("user", "模拟平面度检测")
        session.add("assistant", "请提供模拟测量值")
        session.save(path)
        restored = ChatSession.load(path)
        assert restored.messages == session.messages
        path.write_text("{bad", encoding="utf-8")
        try:
            ChatSession.load(path)
        except json.JSONDecodeError:
            print("正确识别损坏文件")
        else:
            raise AssertionError("应报告损坏")
        try:
            ChatSession.load(Path(directory) / "missing.json")
        except FileNotFoundError:
            print("正确识别缺失文件")
        else:
            raise AssertionError("应报告缺失")
        print("会话恢复测试完成")
```

运行：`python main.py`。断言通过且无未处理异常为基本验收；先自行实现再对照。

## 常见错误
UnicodeDecodeError：确认实际编码；JSONDecodeError：保留损坏文件排查；PermissionError：检查目录权限、Windows文件占用；不要关闭TLS或权限校验来绕过错误。

## 练习与参考答案
1. 捕获缺失文件并新建会话：try: session=ChatSession.load(path)；except FileNotFoundError: session=ChatSession("new")。不要捕获所有异常后覆盖原文件。
2. 将模拟检测结果写入JSON：with path.open("w",encoding="utf-8") as f: json.dump(results,f,ensure_ascii=False,indent=2)；正式保存改用原子写入。
3. 增加版本字段校验测试：写入version=2，预期ValueError。
4. 增加非法角色测试：messages中role="unknown"，预期ValueError。

## 面试题与答案
1. **finally何时执行？** 正常返回或异常传播时通常执行，进程被强制终止等情况除外。
2. **with原理？** 调用上下文管理器进入退出协议，保证常规异常路径清理。
3. **dump和dumps区别？** 写文件对象与返回字符串。
4. **ensure_ascii=False作用？** 非ASCII字符不转义，仍须指定UTF-8。
5. **JSON解析成功为何还需验证？** 语法合法不保证业务结构合法。
6. **原子替换解决什么？** 避免目标文件暴露部分写入，不解决并发覆盖。
7. **FileNotFoundError和JSONDecodeError区别？** 缺失与内容损坏，应分别处理。
8. **会话持久化等于Agent记忆吗？** 不是，还需检索、上下文选择、权限与生命周期管理。

## 官方资源
- https://docs.python.org/3/tutorial/errors.html
- https://docs.python.org/3/library/pathlib.html
- https://docs.python.org/3/library/json.html
- https://docs.python.org/3/library/tempfile.html
- https://docs.python.org/3/library/os.html#os.replace

## 验收清单
- [ ] 能脱离笔记解释核心概念及C++/Qt区别
- [ ] 独立编写并运行完整源码
- [ ] 修改输入验证边界及异常行为
- [ ] 完成练习并口述面试题
- [ ] 将个人疑问记录到错题目录
