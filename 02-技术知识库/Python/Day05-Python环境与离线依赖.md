# Day05-Python环境与离线依赖

[[Day05-虚拟环境与依赖管理]] · [[Day05-面试题]]

## 基础精讲（65分钟）

### 1. 解释器、模块、包与依赖
解释器是运行 .py 文件的程序。模块通常是一个 .py 文件，导入包可以组织多个模块；发行包是 pip 安装的分发单元，名称不一定与 import 名称相同，例如 Pillow 对应 PIL。标准库随 Python 提供，例如 json；第三方库需额外安装，例如 FastAPI。依赖是程序运行所需的其他软件包，间接依赖是这些包又需要的包。

```python
import sys
print(sys.executable)
print(sys.version)
```
import 加载模块；sys.executable 是当前解释器路径，sys.version 是版本信息。输出因电脑而异。终端命令不要写进 .py 文件。

### 2. 为什么使用虚拟环境
假设旧项目需要某库1.x，新项目需要2.x，安装到同一个环境会相互影响。venv 为每个项目提供独立的包安装位置，不是虚拟机，也不隔离操作系统、网络或GPU驱动。

Windows PowerShell，在项目目录执行：
```powershell
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip --version
.\.venv\Scripts\python.exe -c "import sys; print(sys.prefix != sys.base_prefix)"
```
-m 表示以模块方式执行，venv 是标准库模块，.venv 是目标目录；-c 执行一段短代码。最后输出 True。无需激活即可直接使用该解释器。可选激活命令：`.\.venv\Scripts\Activate.ps1`，退出用 deactivate。激活仅改变当前终端环境，不能改变已经启动的程序。若脚本策略阻止激活，直接使用解释器路径，不必降低安全策略。

银河麒麟/Linux：
```bash
python3 -m venv .venv
.venv/bin/python -m pip --version
```
如果系统缺少 venv 组件，按发行版的软件源及管理员规范安装相应组件。不要随意修改系统 Python。

### 3. pip 与安装过程
pip 是 Python 包安装器，PyPI 是公开包索引。pip 会解析版本约束并安装依赖。以下联网示例仅在获准联网的开发机执行：
```powershell
.\.venv\Scripts\python.exe -m pip install "requests>=2.32,<3"
.\.venv\Scripts\python.exe -m pip show requests
.\.venv\Scripts\python.exe -m pip list
.\.venv\Scripts\python.exe -m pip check
```
install 安装；show 查看单包元数据；list 列出已装包；check 检查已装包声明的依赖是否兼容。引号保护版本约束，>= 表示至少该版本，< 表示不包含上限。这里是语法示例，不是最新安全版本声明。使用 python -m pip 可明确绑定解释器。
```python
import requests
print(requests.__version__)
```
这段仅导入，不发送 HTTP 请求；输出为实际安装版本。卸载命令 pip uninstall requests 只在明确需要时执行，不会自动清理所有间接依赖。

### 4. requirements.txt 与环境复现
手写直接依赖示例：
```text
requests>=2.32,<3
```
安装：python -m pip install -r requirements.txt，-r 表示读取文件。pip freeze 输出当前环境安装包的版本快照，通常含间接依赖，不是跨平台通用锁文件，也不保证供应链安全。
```powershell
.\.venv\Scripts\python.exe -m pip freeze | Set-Content -Encoding utf8 requirements-lock.txt
```
Linux 可用 `.venv/bin/python -m pip freeze > requirements-lock.txt`。在干净环境重新安装并运行测试才能验证复现。Git 应提交源码和依赖声明，不提交 .venv、密钥或含本机路径的诊断报告。

### 5. VS Code 与排错
打开命令面板 Ctrl+Shift+P，选择 Python: Select Interpreter，选项目 .venv 下的解释器。若 IDE 与终端表现不同，两边分别 print(sys.executable)，再检查 python -m pip --version。ModuleNotFoundError 不一定是没安装，也可能是解释器错误、导入名称错误或本地同名文件遮蔽。


离线交付：匹配目标平台的wheelhouse、版本声明、哈希验证、离线安装与回归测试。