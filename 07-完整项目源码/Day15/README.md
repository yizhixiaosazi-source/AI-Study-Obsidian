# Day15 本地模型API
先执行 ollama list，确认已安装模型与服务，必要时在原始脚本里改 model tag。

```bash
python -m pip install -r requirements.txt
python ollama_chat.py
python -m unittest -v test_ollama_chat.py
```
保密环境仅用已批准离线依赖，不联网安装；练习用公开模拟问题。原始脚本以非流式请求读取 message.content。新增mock测试在云端系统Python、Requests 2.32.3运行2项均通过，非真实模型测试。未验证Windows/银河麒麟实际环境及Obsidian本机同步。
