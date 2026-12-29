---
date: 2026-12-29
day: 16
tags: [Python, Ollama, HTTP]
---

[[学习首页]]
# Day16｜Python HTTP 请求、超时与异常处理

上一课 [[Day15-Ollama本地大模型API]]；下一课 [[Day17课程索引]]（待建）。

归档：保留原课可读内容与完整原始程序，交互自测改为新编静态复习题，仅供选学。

## 二、今日必做任务（40分钟）

今天解决一个实际工程问题：**当本地大模型服务没有启动、响应太慢或者返回错误时，如何保证自己的程序不会直接异常退出？**

- [ ] 检查本机已安装的模型，5分钟
- [ ] 理解连接和读取超时，10分钟
- [ ] 跑通正常请求或一次连接失败，15分钟
- [ ] 运行 mock 测试、回顾错误类型，10分钟

**忙碌版（20分钟）：** 直接运行今日代码，将端口从11434修改为一个确认没有服务监听的端口，观察是否能够正确提示连接失败。

**验收标准：** 至少成功验证一次异常处理，不出现未捕获的网络异常导致程序退出。不要求补做昨天的练习。

## 三、基础精讲：HTTP 请求为什么会失败？

昨天的程序主要考虑正常情况下如何获取模型回答。但真正的商业软件必须考虑异常情况。

HTTP 请求的不同阶段可能产生不同类型的异常。

### 3.1 常见网络异常

| 异常类型 | 中文含义 | 实际场景 |
|--------|--------|--------|
| ConnectionError | 连接错误 | Ollama 没启动 |
| ConnectTimeout | 连接超时 | 无法及时建立连接 |
| ReadTimeout | 读取超时 | 模型长时间没有返回数据 |
| HTTPError | HTTP 状态错误 | 模型不存在、服务内部错误 |
| JSONDecodeError | JSON 解析错误 | 返回内容不是合法 JSON |
| KeyError | 字典键不存在 | 返回结构不符合预期 |
| RequestException | Requests 基础异常 | 其他请求相关错误 |

### 3.2 连接超时与读取超时

```python
response = requests.post(
    url,
    json=payload,
    timeout=(3, 120)
)
```

这里的 `(3, 120)` 是 Python 元组（tuple），包含两个数值。

- `3`：连接超时时间，单位为秒。
- `120`：读取超时时间，单位为秒。

本地 Ollama 服务通常很快就能建立连接，但大模型加载权重和生成回答可能需要较长时间。因此，连接超时可以较短，而读取超时应结合模型性能设置。

**注意：读取超时并不等于整个请求的最大总耗时。** 它主要限制等待服务端数据的时间间隔。

## 超时参数理解练习（静态替代）
`timeout=(3, 120)`：连接等待3秒、读取等待120秒，不是总时间上限。

## 四、Python 异常处理语法

### 4.1 try、except

先看一个与网络无关的简单例子：

```python
try:
    number = int("abc")
    print(number)

except ValueError:
    print("无法转换为整数")
```

运行结果：

```text
无法转换为整数
```

`try` 表示尝试执行可能产生异常的代码；`except` 表示捕获指定类型的异常并执行处理逻辑。

它与 C++ 的 `try/catch` 思想相同。

### 4.2 多种异常分别处理

```python
try:
    response = requests.get(
        "http://127.0.0.1:11434/api/tags",
        timeout=(3, 10)
    )

    response.raise_for_status()

except requests.exceptions.Timeout:
    print("请求超时")

except requests.exceptions.ConnectionError:
    print("无法连接服务")

except requests.exceptions.RequestException:
    print("其他请求错误")
```

需要注意异常捕获顺序。更具体的异常应当放在更通用的父类异常前面，否则可能提前被父类捕获。

## 五、今日独立实操源码

创建 `ollama_client.py`，不依赖之前课程的任何源码。

```python
import requests

def chat(model, question):

    url = "http://127.0.0.1:11434/api/chat"

    payload = {
        "model": model,
        "messages": [
            {
                "role": "user",
                "content": question
            }
        ],
        "stream": False
    }

    try:
        response = requests.post(
            url,
            json=payload,
            timeout=(3, 120)
        )

        response.raise_for_status()

        result = response.json()
        answer = result["message"]["content"]

        if not isinstance(answer, str):
            raise TypeError("回答不是字符串")

        return answer

    except requests.exceptions.ConnectTimeout:
        print("建立连接超时")

    except requests.exceptions.ReadTimeout:
        print("等待模型回答超时")

    except requests.exceptions.ConnectionError:
        print("无法连接 Ollama 服务")

    except requests.exceptions.HTTPError as e:
        print("HTTP 错误：", e.response.status_code)

    except requests.exceptions.JSONDecodeError:
        print("服务返回的不是合法 JSON")

    except requests.exceptions.RequestException:
        print("其他网络请求异常")

    except (KeyError, TypeError):
        print("模型响应结构异常")

    return None

if __name__ == "__main__":

    answer = chat(
        "deepseek-r1:8b",
        "请简述工业检测中公差的含义。"
    )

    if answer is not None:
        print("模型回答：", answer)
    else:
        print("本次问答失败")
```

### 5.1 安装与运行

```bash
python -m pip install requests
ollama list
python ollama_client.py
```

如果本地没有 `deepseek-r1:8b`，替换成已经安装的本地模型即可。

银河麒麟 Linux 环境可根据实际配置使用 `python3`。企业离线环境使用审核过的离线依赖包。

### 5.2 新增语法逐项解释

| 语法 | 解释 |
|--------|--------|
| `def chat(model, question)` | 定义具有两个参数的函数 |
| `return answer` | 将模型回答返回给调用者 |
| `except ... as e` | 将捕获的异常对象赋值给变量 e |
| `return None` | 返回空值，表示本次调用失败 |
| `isinstance(answer, str)` | 判断回答是否为字符串类型 |
| `raise TypeError(...)` | 主动抛出类型异常 |
| `is not None` | 判断对象不是 None |
| `__name__ == "__main__"` | 仅在直接运行文件时执行入口代码 |

`None` 可以暂时类比为 C++ 中表示缺失结果的空值，但它不是 C++ 的空指针。

今天使用字符串或 `None` 作为返回结果，是为了降低初学阶段的复杂度。正式项目中可以进一步定义统一的错误码和响应结构。

## 六、验证三种运行情况

| 测试 | 操作 | 预期结果 |
|--------|--------|--------|
| 正常调用 | 使用正确端口及模型 | 打印模型回答 |
| 连接失败 | 改为未监听的端口 | 提示无法连接 |
| 读取超时 | 将读取超时改为极短时间 | 可能提示等待模型回答超时 |
| HTTP 错误（选做） | 使用不存在的模型名称 | 提示 HTTP 错误 |

极短读取超时不一定每次都能稳定复现异常，正式自动化测试应使用模拟异常或可控的延迟服务。

## 网络异常模拟器（静态内容）
对照上表预期提示，使用下面的 mock 测试复现各分支。

## 七、C++/Qt 技术对照

| 功能 | Python Requests | Qt 5.15.2 |
|--------|--------|--------|
| 发送请求 | requests.post | QNetworkAccessManager::post |
| 接收响应 | Response | QNetworkReply |
| HTTP 状态码 | status\_code | HttpStatusCodeAttribute |
| 网络错误 | ConnectionError | QNetworkReply::NetworkError |
| 超时控制 | timeout | QTimer、传输超时设置 |
| JSON 解析 | response.json() | QJsonDocument::fromJson |
| 异常处理 | try/except | 网络错误信号及状态判断 |
| 非阻塞通信 | 需要额外异步方案 | 信号槽机制 |

这里有一个值得提前记住的区别：Requests 默认是同步阻塞调用，而 Qt 的 QNetworkAccessManager 采用异步请求机制。

明天实现 Qt 客户端时，不需要为了等待模型回答而阻塞 GUI 主线程。

---

## 八、完整课程扩展知识（选学）

以下内容供后续复习，今晚不强制完成。

### 8.1 HTTP 状态码与排查思路

| 状态码 | 含义 | 建议处理 |
|--------|--------|--------|
| 200 | 请求成功 | 继续校验响应内容 |
| 400 | 请求参数错误 | 检查 JSON 结构 |
| 401 | 未通过身份认证 | 检查认证配置 |
| 403 | 没有访问权限 | 检查权限 |
| 404 | 资源不存在 | 检查接口及模型名称 |
| 429 | 请求过多 | 限流及退避 |
| 500 | 服务内部错误 | 查看服务日志 |
| 503 | 服务暂不可用 | 检查负载及服务状态 |

### 8.2 自动化测试：不启动 Ollama 也能测试异常

Python 标准库中的 `unittest.mock` 可以模拟网络请求结果。

创建 `test_ollama_client.py`：

```python
import unittest
from unittest.mock import patch

import requests

from ollama_client import chat

class TestOllamaClient(unittest.TestCase):

    @patch("ollama_client.requests.post")
    def test_success(self, mock_post):

        mock_post.return_value.json.return_value = {
            "message": {
                "content": "模拟检测规程回答"
            }
        }

        result = chat("mock-model", "测试问题")

        self.assertEqual(
            result,
            "模拟检测规程回答"
        )

    @patch("ollama_client.requests.post")
    def test_connection_error(self, mock_post):

        mock_post.side_effect = (
            requests.exceptions.ConnectionError()
        )

        self.assertIsNone(
            chat("mock-model", "测试问题")
        )

    @patch("ollama_client.requests.post")
    def test_read_timeout(self, mock_post):

        mock_post.side_effect = (
            requests.exceptions.ReadTimeout()
        )

        self.assertIsNone(
            chat("mock-model", "测试问题")
        )

    # 新增回归测试：检查失败契约、非法响应和请求参数。
    @patch("ollama_client.requests.post")
    def test_request_parameters(self, mock_post):
        mock_post.return_value.json.return_value = {"message": {"content": "模拟文本"}}
        self.assertEqual(chat("mock-model", "测试问题"), "模拟文本")
        mock_post.assert_called_once_with(
            "http://127.0.0.1:11434/api/chat",
            json={"model": "mock-model", "messages": [{"role": "user", "content": "测试问题"}], "stream": False},
            timeout=(3, 120),
        )

    @patch("ollama_client.requests.post", side_effect=requests.exceptions.ConnectTimeout)
    def test_connect_timeout(self, mock_post):
        self.assertIsNone(chat("mock-model", "测试问题"))

    @patch("ollama_client.requests.post")
    def test_http_error(self, mock_post):
        response = requests.Response()
        response.status_code = 404
        mock_post.return_value.raise_for_status.side_effect = requests.exceptions.HTTPError(response=response)
        self.assertIsNone(chat("mock-model", "测试问题"))

    @patch("ollama_client.requests.post")
    def test_missing_key(self, mock_post):
        mock_post.return_value.json.return_value = {}
        self.assertIsNone(chat("mock-model", "测试问题"))

    @patch("ollama_client.requests.post")
    def test_non_text(self, mock_post):
        mock_post.return_value.json.return_value = {"message": {"content": 42}}
        self.assertIsNone(chat("mock-model", "测试问题"))

    @patch("ollama_client.requests.post")
    def test_json_decode(self, mock_post):
        mock_post.return_value.json.side_effect = requests.exceptions.JSONDecodeError("bad JSON", "x", 0)
        self.assertIsNone(chat("mock-model", "测试问题"))

    @patch("ollama_client.requests.post", side_effect=requests.exceptions.RequestException)
    def test_other_request_error(self, mock_post):
        self.assertIsNone(chat("mock-model", "测试问题"))

if __name__ == "__main__":
    unittest.main()

```

运行：

```bash
python -m unittest -v
```

原课3项测试原样保留，并新增7项回归测试；在 Python 3 的 Requests 2.32.3 环境运行 `python -m unittest -v`，10项通过。未连接真实 Ollama。

Mock 的意义是模拟外部依赖，让测试不依赖真实大模型、显卡性能和网络状态。这在后续 RAG 和 Agent 工程开发中非常常见。


## 九、知识自测（归档时新编替代题，原交互不可见，不增加必做任务）
1. timeout=(3,120) 是最大总耗时吗？答：不是，读取超时限制等待数据的间隔。
2. 404 是连接失败吗？答：不是，已收到 HTTP 响应。
3. 返回 content:42 应如何处理？答：类型异常，返回 None，不能显示成成功回答。
4. 为什么用 is not None？答：成功值是字符串，失败值固定为 None；不把错误字符串当成成功。
5. 为什么先捕获具体异常？答：父类在前可能提前捕获子类，无法区分提示。

## 十、资源与次课
[[Day16-HTTP超时机制]] · [[Day16-网络异常处理]] · [[Day16-面试题]] · [[Day16课程索引]]

[Requests 快速入门](https://requests.readthedocs.io/en/latest/user/quickstart/) · [Python 异常](https://docs.python.org/zh-cn/3/tutorial/errors.html) · [unittest.mock](https://docs.python.org/3/library/unittest.mock.html) · [Ollama 文档](https://docs.ollama.com/)

Day17 将在 Qt 5.15.2 / C++11 中实现非流式模型调用。今天只验证一次异常，无需补课，22:10结束。
