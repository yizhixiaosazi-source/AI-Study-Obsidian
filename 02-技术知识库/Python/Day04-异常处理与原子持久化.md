---
tags: [Python, 技术知识点]
---
# 异常处理与原子持久化

[[Day04-异常处理与JSON持久化-详细版]] · [[Day04-面试题]] · [[学习首页]]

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

## 排错
UnicodeDecodeError：确认实际编码；JSONDecodeError：保留损坏文件排查；PermissionError：检查目录权限、Windows文件占用；不要关闭TLS或权限校验来绕过错误。

## 官方参考
https://docs.python.org/3/tutorial/errors.html

https://docs.python.org/3/library/pathlib.html

https://docs.python.org/3/library/json.html

https://docs.python.org/3/library/tempfile.html

https://docs.python.org/3/library/os.html#os.replace
