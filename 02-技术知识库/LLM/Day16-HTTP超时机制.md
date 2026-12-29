---
date: 2026-12-29
day: 16
tags: [Python, Ollama, HTTP]
---

[[学习首页]]
# Day16-HTTP超时机制
[[Day16-PythonHTTP请求与异常处理]]
连接超时约束建立连接的等待，读取超时约束等待响应数据的时间。requests timeout=(3,120) 单位秒，不保证总耗时。模型冷启动可能较慢。ConnectTimeout 同时继承 ConnectionError 与 Timeout，先捕获 Timeout。Qt 使用异步请求和定时器取消，不在GUI线程阻塞。
