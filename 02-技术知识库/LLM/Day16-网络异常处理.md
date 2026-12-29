---
date: 2026-12-29
day: 16
tags: [Python, Ollama, HTTP]
---

[[学习首页]]
# Day16-网络异常处理
[[Day16-PythonHTTP请求与异常处理]]
ConnectionError：服务未监听等网络问题。Timeout：连接或读取超时。HTTPError：raise_for_status 检测4xx/5xx。ValueError、KeyError、TypeError：JSON或结构不符。按类别提示，避免无限重试。生产日志只记录必要元数据。

原课失败契约：异常时打印错误提示并返回 None；正常时只返回字符串。`is not None` 区分成功。`ConnectTimeout` 与 `ReadTimeout` 先于通用异常处理；JSONDecodeError 先于 RequestException 处理；非字符串、缺字段按结构异常处理。
