---
date: 2026-12-28
day: 15
tags: [AI, Ollama, LLM, HTTP, Python, Qt]
---
# Day15-Ollama本地大模型API
[[学习首页]] · [[Day15课程索引]] · [[Day15-Ollama本地大模型API]] · [[Day15-Ollama运行架构]] · [[Day15-ChatAPI与JSON解析]] · [[Day15-面试题]]

上一课：[[Day14-FastAPI服务封装与阶段复盘]]；下一课：Day16 HTTP超时与异常处理。

原课程日期：2026-12-28。原始可读内容归档与新增练习分开标识；未确认个人打卡。

## 今日必做（40分钟）
- [ ] 5分钟：ollama list 检查已装模型。
- [ ] 5分钟：访问 http://127.0.0.1:11434/api/tags 检查服务。
- [ ] 20分钟：运行原始脚本并替换实际模型名称。
- [ ] 10分钟：复述 POST 请求、JSON 响应和 message.content。
忙碌版20分钟：用已装模型跑通一次即可；通勤仅阅读，22:10后不加课。

## 补充练习（5道新编替代自测，原交互题正文不可读）
1. Ollama 是模型本身吗？答：不是，是本地模型运行和调用工具。
2. GET /api/tags 返回什么？答：可用本地模型信息，用实际名称。
3. stream=false 的响应形态？答：生成完毕的一份JSON对象。
4. 如何取回答？答：result["message"]["content"]，逐层按键取值。
5. 为什么先 raise_for_status？答：遇HTTP错误先抛异常，不当成正常结构解析。

## 归档验证
原课程互动组件不可完整转换，原始交互仍在原课链接。源码原样保存；新增测试用系统 Python、Requests 2.32.3 实际运行两项 mock unittest 全通过（成功返回中文、HTTP错误停止解析）。没有真实 Ollama、用户电脑或 Obsidian 同步验收。

## 二、理解本地大模型调用架构

你之前已经接触过 Ollama、DeepSeek-R1 和 Qwen。今天要从使用模型的人，转变为调用模型的开发者。



本地推理架构示意：应用通过 HTTP 接口调用模型，而不是直接操作模型权重。

| 组件 | 作用 | 类比 |
|--------|--------|--------|
| LLM | 大语言模型 | 核心算法 |
| Ollama | 管理并运行模型 | 算法运行服务 |
| API | 对外调用接口 | 软件模块接口 |
| Prompt | 输入给模型的指令 | 函数输入参数 |
| Response | 模型生成的回答 | 函数输出 |
| JSON | 数据交换格式 | QJsonObject |

Ollama 本身不是某个特定的大语言模型。它是帮助你运行和调用模型的工具。

## 三、检查本地运行环境

### 3.1 查看已经安装的模型

打开 PowerShell 或 Linux 终端：

```bash
ollama list
```

示例输出（不是你的实际设备检测结果）：

```text
NAME              SIZE
deepseek-r1:8b    5.2 GB
qwen2.5:7b        4.7 GB
```

今天优先使用你已经安装的模型，不需要额外下载。

### 3.2 检查 API 服务

浏览器访问：

http://127.0.0.1:11434/api/tags

如果 Ollama 正常运行，通常会看到包含模型信息的 JSON 数据。

如果无法连接，可以检查 Ollama 是否已经启动，必要时执行：

```bash
ollama serve
```

如果服务已经在运行，则不需要重复启动。

## 四、认识 Ollama Chat API

接口地址：

```text
POST http://127.0.0.1:11434/api/chat
```

请求体示例：

```json
{
    "model": "deepseek-r1:8b",
    "messages": [
        {
            "role": "user",
            "content": "请用一句话解释什么是轮廓仪。"
        }
    ],
    "stream": false
}
```

### 参数详解

| 参数 | 数据类型 | 含义 |
|--------|--------|--------|
| model | str | 指定模型名称 |
| messages | list | 对话消息列表 |
| role | str | 消息发送者角色 |
| content | str | 消息内容 |
| stream | bool | 是否采用流式输出 |

其中 `role` 常见的取值如下：

| 角色 | 作用 |
|--------|--------|
| system | 设置模型行为和任务要求 |
| user | 用户提出的问题 |
| assistant | 模型回答或历史助手消息 |

### 为什么今天使用 stream: false？

**非流式输出**



生成完成后接收完整响应，解析简单。

**流式输出**

边生成边接收，交互体验更好，但解析更复杂。

今天先掌握非流式输出，12月31日再专门学习流式响应与缓冲区处理。

## 五、今日最小可运行源码

### 5.1 安装 requests

```bash
python -m pip install requests
```

公司保密环境应使用审核过的离线依赖包，不直接联网安装。

### 5.2 创建 ollama\_chat.py

```python
import requests

url = "http://127.0.0.1:11434/api/chat"

payload = {
    "model": "deepseek-r1:8b",
    "messages": [
        {
            "role": "user",
            "content": "请用一句话解释什么是轮廓仪。"
        }
    ],
    "stream": False
}

response = requests.post(
    url,
    json=payload,
    timeout=180
)

response.raise_for_status()

result = response.json()

answer = result["message"]["content"]

print(answer)
```

运行：

```bash
python ollama_chat.py
```

如果本地安装的模型不是 `deepseek-r1:8b`，将代码中的模型名称替换成 `ollama list` 显示的实际名称。

预期输出示例：

```text
轮廓仪是一种用于测量工件表面轮廓、
形状及相关几何参数的精密测量仪器。
```

大模型的实际回答可能不同。本次没有在你的本地环境运行 Ollama，因此不能保证实际输出与示例完全一致。

## 六、逐行理解 Python 代码

| Python 代码 | 功能 | Qt 对应概念 |
|--------|--------|--------|
| `import requests` | 导入 HTTP 请求库 | include 网络模块 |
| `payload = {...}` | 构建字典 | QJsonObject |
| `requests.post()` | 发送 POST 请求 | manager->post() |
| `json=payload` | 将字典编码为 JSON | QJsonDocument::toJson() |
| `timeout=180` | 设置连接和读取超时 | 网络超时机制 |
| `raise_for_status()` | 检查 HTTP 错误 | 检查 HTTP 状态及网络错误 |
| `response.json()` | 解析 JSON | QJsonDocument::fromJson() |
| `print(answer)` | 输出结果 | qDebug() |

需要注意，requests 的超时参数不是整个请求的严格总耗时上限。

今天最重要的一行代码是：

```python
answer = result["message"]["content"]
```

它表示从嵌套的 Python 字典中取出模型回答。

## 九、实际工作场景面试题（选学）

以下为原创模拟社招题，今晚不要求背诵。

**问题1：公司有一个成熟的 Qt 工业检测软件，如何接入本地大模型？**

参考回答：保留现有 Qt 客户端及确定性测量算法，通过 Ollama 提供的 HTTP API 接入本地模型。初期实现非流式问答，再逐步增加异步通信、流式输出、知识库检索和权限控制。

追问：为什么不直接使用 Python 重写整个 Qt 软件？

考点：架构设计、技术选型、存量系统改造。

**问题2：为什么工业检测的最终合格判定不能完全交给大模型？**

参考回答：大模型的生成结果可能存在不确定性。尺寸公差和几何精度判定应由经过验证的确定性算法完成。模型更适合解释检测结果、检索规程和辅助生成报告。

追问：如何让大模型调用现有检测算法？

考点：AI 应用边界、Function Calling。

**问题3：调用 Ollama 后，Qt 界面长时间没有响应，如何解决？**

参考回答：检查是否在 GUI 主线程中进行了阻塞等待。Qt 应使用 QNetworkAccessManager 的异步请求机制，通过信号槽接收响应，并设置合理的超时与取消机制。

追问：如何处理模型分段返回的 JSON 数据？

考点：Qt 异步通信、流式响应。

## 十、第二阶段学习安排

| 日期 | Day | 学习主题 | 时间 |
|--------|--------|--------|--------|
| 12月28日 | 15 | Ollama Chat API | 40分钟 |
| 12月29日 | 16 | 请求超时与异常处理 | 40分钟 |
| 12月30日 | 17 | Qt 非流式模型调用 | 40分钟 |
| 12月31日 | 18 | 流式响应与缓冲区 | 40分钟 |
| 1月1日 | 19 | 请求失败排查复习 | 10分钟 |
| 1月2日 | 20 | Qt 流式输出与中文显示 | 75分钟 |
| 1月3日 | 21 | Qt 本地 AI 问答原型 | 75分钟 |

#### 本周项目目标



拟实现的 Qt 5.15.2 / C++11 / qmake 本地问答客户端界面，尚未完成开发。


