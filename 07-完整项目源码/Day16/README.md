# Day16
[[Day16-PythonHTTP请求与异常处理]]

原课 §5 的 `ollama_client.py` 原样保存。正常返回字符串，失败打印错误并返回 None。

安装：`python -m pip install -r requirements.txt`；运行 `ollama list` 核对模型名后运行 `python ollama_client.py`。只使用本地已安装的模型及模拟问题；生产服务不为练习而停止。忙碌版：临时改为确认无监听的本机端口，观察错误后改回11434，或直接运行 mock。

测试：`python -m unittest -v`。原课3项和新增7项在 Requests 2.32.3 环境实测 10/10 通过，无真实 Ollama 调用。本地 Windows/银河麒麟运行未验证。
