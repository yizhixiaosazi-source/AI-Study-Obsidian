---
date: 2026-12-28
day: 15
tags: [AI, Ollama, LLM, HTTP, Python, Qt]
---
# Ollama运行架构
[[学习首页]] · [[Day15课程索引]] · [[Day15-Ollama本地大模型API]] · [[Day15-Ollama运行架构]] · [[Day15-ChatAPI与JSON解析]] · [[Day15-面试题]]

上一课：[[Day14-FastAPI服务封装与阶段复盘]]；下一课：Day16 HTTP超时与异常处理。

应用（Python/Qt）→ HTTP POST → 本地Ollama服务（默认127.0.0.1:11434）→ 已安装模型 → CPU/GPU/内存 → JSON回答。

- 模型不是API：模型负责推理；服务负责加载和运行模型，应用通过HTTP发送输入。
- 先用 ollama list 与 GET /api/tags 确认模型实际完整tag，不必下载新模型。
- 本地服务不等于绝对安全；不得用真实保密文档做示例；避免开放监听或记录敏感提示词。
- Qt保留确定性算法与GUI，后续使用QNetworkAccessManager异步通信。非流式等待完整响应；流式后续按行解析。

[Ollama文档](https://docs.ollama.com/api/chat) · [模型列表](https://docs.ollama.com/api/tags)
