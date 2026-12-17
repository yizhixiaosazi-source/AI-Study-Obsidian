---
date: 2026-12-17
day: 4
tags: [AI转岗, Python, 每日课程]
---
# Day04-异常处理与JSON持久化

[[学习首页]] · [[Day03-Python面向对象]] · [[Day04-异常处理与原子持久化]] · [[Day04-面试题]]

目标：从零掌握异常、文件与JSON。工作日必学90–120分钟，其余作为选学。

## 基础精讲（必学，约85分钟）

> [!tip] 先学会读写普通文件，再学习保存结构化会话。以下小例子可分别保存为 .py 文件执行，无需安装第三方库。

### 1. 认识错误与 traceback
语法错误是代码无法解析，运行时异常是执行过程中失败，逻辑错误则可能正常运行但结果不对。阅读 traceback 先看末行异常类型和描述，再找自己文件的行号。
```python
try:
    value = float("abc")
except ValueError as exc:
    print("数字格式错误：", exc)
else:
    print("转换成功", value)
finally:
    print("操作结束")
```
try 中放可能失败的语句；except 捕获指定类型；as exc 将异常对象绑定到变量；else 仅在 try 无异常时执行；finally 通常无论成功或失败都执行。C++ 的 catch 对应 except，throw 对应 raise。Qt 的 QFile::open 常返回 bool 并提供 errorString，Python open 通常抛异常。raise ValueError("公差不能为负") 主动报告非法数据；裸 raise 在异常处理过程中重新抛出。不要用 except: pass 隐藏错误。具体子类异常先捕获，例如 JSONDecodeError 在 ValueError 前。

### 2. 文件模式、编码、with
```python
with open("notes.txt", "w", encoding="utf-8") as f:
    f.write("工业检测助手\n")
with open("notes.txt", "a", encoding="utf-8") as f:
    f.write("第二行\n")
with open("notes.txt", "r", encoding="utf-8") as f:
    print(f.read())
```
| 模式 | 含义 | 注意 |
|---|---|---|
| r | 只读 | 文件不存在报错 |
| w | 写入 | 打开即截断已有内容 |
| a | 追加 | 保留原内容 |
| x | 独占创建 | 已存在报错 |
| rb/wb | 二进制 | 不指定文本编码 |
| r+ | 读写 | 不自动截断 |
with 是上下文管理语法，退出时关闭文件，类似 RAII。read() 读取全部，readline() 读取一行，for line in f 可逐行处理大文本。str 是 Unicode 文本，bytes 是字节；"中文".encode("utf-8") 转字节，再 decode("utf-8") 还原。不要使用 errors="ignore" 隐藏数据损坏。

### 3. pathlib：跨平台路径
```python
from pathlib import Path
base = Path(__file__).resolve().parent
path = base / "sessions" / "demo.json"
path.parent.mkdir(parents=True, exist_ok=True)
print(path.exists())
```
Path.cwd() 是当前工作目录，__file__ 是脚本路径，交互环境可能没有 __file__。/ 是重载的路径拼接操作。path.name、suffix、parent 分别表示文件名、后缀、父目录；is_file 判断文件，glob("*.txt") 扫描一层，rglob 递归扫描。Windows 路径可用原始字符串 r"D:\\AI\\demo"（实际写法使用单个反斜杠）。Qt 对应 QDir 和 QFileInfo。不要把用户任意输入直接用作服务端文件路径。

### 4. JSON 从对象到字符串再到对象
```python
import json
data = {"name": "平面度", "passed": True, "result": None}
text = json.dumps(data, ensure_ascii=False, indent=2)
print(text)
print(type(text))      # str
restored = json.loads(text)
print(type(restored))  # dict
print(restored["passed"])
```
| 函数 | 输入 | 输出 |
|---|---|---|
| dumps | Python对象 | JSON字符串 |
| loads | JSON文本或字节 | Python对象 |
| dump | 对象和文件对象 | 写文件 |
| load | 文件对象 | Python对象 |
JSON 字段使用双引号，true/false/null 对应 True/False/None。tuple 写入后变成数组，读回变成 list。Decimal、datetime 默认不支持，需明确转换。ensure_ascii=False 让中文不转义，indent=2 让结构容易阅读。Qt QJsonDocument::toJson/fromJson 完成同类转换。
```python
with open("result.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
with open("result.json", encoding="utf-8") as f:
    restored = json.load(f)
```
这段是教学入门写法，正式保存重要文件时不能直接截断。解析成功也不代表数据结构符合业务，例如 {"messages":123} 合法却不是消息列表。禁止用 eval 解析外部JSON。

### 5. 会话持久化的设计
内存数据关闭程序后丢失；持久化将对象转换为可恢复的文件。流程：校验输入 → 序列化 → 同目录临时文件 → 同步并关闭 → os.replace → 读取时解析与校验。类似 Qt QSaveFile。原子替换不能解决并发写入覆盖和全部断电场景。文件缺失可以按首次启动处理，损坏必须保留原文件并报告，不可悄悄重置。

---

## 进阶复习与工程原理（选学）

### 1. 异常处理（25分钟）
try包裹可能失败的操作，except捕获特定异常，else仅在try无异常时执行，finally用于清理。raise主动抛出；raise ... from exc保留原因。不要用裸except吞掉错误。C++异常与Python异常均可传播；Qt常用返回值和errorString报告I/O失败。
### 2. 文件与路径（20分钟）
with自动调用上下文管理器清理资源，近似RAII作用域管理；open指定encoding="utf-8"，避免Windows与Linux默认编码差异。pathlib.Path近似QDir/QFileInfo组合，使用/拼接路径。用户输入不可直接当文件路径，生产环境应限制在指定目录。
### 3. JSON（20分钟）
dump/load操作文件对象，dumps/loads操作字符串。ensure_ascii=False保留中文可读性，indent便于调试。JSON解析成功不代表结构正确；必须验证字段、类型和角色。Decimal、datetime需显式转换。禁止使用eval解析外部JSON。
### 4. 原子写入（20分钟）
直接覆盖文件可能在写入中断时留下半截JSON。先在同一目录写临时文件，再os.replace替换，类似Qt QSaveFile。原子替换不等于多进程锁或断电绝对持久；并发写入仍需协调。文件不存在与文件损坏应区别处理，损坏时不能静默重置。
### 5. AI工程用途（10分钟）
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

## 场景面试与复盘
完成 [[Day04-面试题]] 里的10道场景题。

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
