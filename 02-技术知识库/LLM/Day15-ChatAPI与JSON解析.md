---
date: 2026-12-28
day: 15
tags: [AI, Ollama, LLM, HTTP, Python, Qt]
---
# Chat API与JSON解析
[[学习首页]] · [[Day15课程索引]] · [[Day15-Ollama本地大模型API]] · [[Day15-Ollama运行架构]] · [[Day15-ChatAPI与JSON解析]] · [[Day15-面试题]]

上一课：[[Day14-FastAPI服务封装与阶段复盘]]；下一课：Day16 HTTP超时与异常处理。

请求：POST http://127.0.0.1:11434/api/chat，model、messages（role/content）、stream=false。示例模型deepseek-r1:8b，不一定已安装。

```json
{"model":"deepseek-r1:8b","messages":[{"role":"user","content":"请用一句话解释什么是轮廓仪。"}],"stream":false}
```

响应示例：`{"message":{"role":"assistant","content":"轮廓仪是测量仪器。"},"done":true}`（模拟）。Python字典嵌套：result["message"]["content"]。Qt用QJsonDocument及QJsonObject。先检查HTTP状态再解析JSON；状态200不保证结构正确。timeout=180为连接、读取超时，非整个调用全局截止。下一课再处理异常。

[Requests超时说明](https://requests.readthedocs.io/en/latest/user/quickstart/#timeouts)
