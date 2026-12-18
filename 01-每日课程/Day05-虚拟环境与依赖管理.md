---
date: 2026-12-18
day: 5
tags: [Python, AI转岗, 依赖管理]
---
# Day05-虚拟环境与依赖管理

[[学习首页]] · [[Day04-异常处理与JSON持久化]] · [[Day06-类型注解与数据校验]]（计划） · [[Day05-Python环境与离线依赖]] · [[Day05-面试题]]

## 学习目标与时间（110分钟）
复习5分钟、基础65分钟、项目25分钟、练习与面试15分钟；完整面试复盘和离线安装作为选学。今天不要求联网安装任何包。
## 前置复习
Day04 的 JSON 保存、Path 路径、try/except。想一想：为何文件不存在与文件损坏要分别处理？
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

## AI实际用途与C++/Qt对照
Qt项目通过 .pro/CMake 管理构建与链接依赖；Python的requirements声明运行包，venv隔离安装位置。两者都需管理版本和目标平台，但pip不是编译器，venv也不是Qt Kit。FastAPI、OpenAI SDK、向量库客户端可分别装在项目环境；Ollama服务和模型权重不由venv自动管理。

## 进阶选学：离线部署
在经批准的联网、与目标平台匹配的机器执行：
```bash
python -m pip download --only-binary=:all: -r requirements-lock.txt -d wheelhouse
```
将经审核的wheelhouse及依赖文件转移至离线机，在目标venv执行：
```bash
python -m pip install --no-index --find-links=wheelhouse -r requirements-lock.txt
python -m pip check
```
--no-index 禁用包索引；--find-links 指定本地制品目录；--only-binary=:all: 要求wheel，若无匹配wheel则停止并按批准流程构建。wheel是预构建发行格式，平台、CPU架构、Python ABI必须兼容。记录哈希、来源及版本；不关闭证书校验。此流程未在真实麒麟机器验证。

## 独立项目：AI开发环境自检工具
目录 07-完整项目源码/Day05/，含 main.py、test_main.py、.gitignore。仅标准库，无网络调用。
### main.py
```python
import sys
import json
from importlib.metadata import version, PackageNotFoundError
from pathlib import Path

def inspect_environment(packages):
    result = {"python": sys.version.split()[0],
              "executable": sys.executable,
              "virtual_env": sys.prefix != sys.base_prefix,
              "packages": {}}
    for name in packages:
        try:
            result["packages"][name] = version(name)
        except PackageNotFoundError:
            result["packages"][name] = None
    return result

def main():
    report = inspect_environment(["pip", "fastapi", "openai"])
    path = Path(__file__).resolve().parent / "environment.json"
    path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
```
### test_main.py
```python
import unittest
from main import inspect_environment

class EnvironmentTest(unittest.TestCase):
    def test_missing(self):
        result = inspect_environment(["nonexistent-demo-package-xyz123"])
        self.assertIsNone(result["packages"]["nonexistent-demo-package-xyz123"])
    def test_structure(self):
        result = inspect_environment([])
        self.assertIsInstance(result["virtual_env"], bool)
        self.assertTrue(result["executable"])
        self.assertEqual(result["packages"], {})

if __name__ == "__main__":
    unittest.main()
```
运行：进入源码目录，创建venv，Windows执行 .\.venv\Scripts\python.exe main.py，再执行 .\.venv\Scripts\python.exe -m unittest -v；Linux使用 .venv/bin/python。
inspect_environment接收包名列表，version查询发行包元数据，未安装时捕获PackageNotFoundError并记录None；sys.prefix与base_prefix不同表示venv；Path定位脚本目录，write_text输出UTF-8 JSON。预期报告含python、executable、virtual_env和packages，未安装包为null；测试预期Ran 2 tests与OK。报告含本机路径，仅本地保存。

## 分层练习与答案
1. 基础：判断当前解释器是否venv。答案：import sys; print(sys.prefix != sys.base_prefix)。
2. 基础：为何安装包推荐python -m pip？答案：让指定解释器执行pip，避免PATH中另一环境的pip。
3. 进阶：在自检列表增加pydantic。答案：修改main中的列表，未安装时应显示null，不需要安装来测试。
4. 工程：为两个不同项目建立环境并比较sys.executable。答案：分别在项目目录执行python -m venv .venv，再用各自解释器运行-c命令；路径应不同。
## 常见错误
- No module named pip：确认目标解释器，检查venv创建是否完整；标准CPython可尝试python -m ensurepip，受管系统按管理员规范处理。
- ResolutionImpossible：检查依赖版本约束，在干净环境验证兼容组合。
- No matching distribution：检查Python版本、架构、平台、索引与wheel可用性。
- externally-managed-environment：使用venv，不强行破坏系统包管理。
## 场景面试
[[Day05-面试题]] 共10题，含参考答案、追问、考察点。

### 1. IDE能导入openai，终端不能，如何定位？

参考回答：比较两处sys.executable与pip路径，使用目标解释器-m pip安装，重新运行导入验证。

追问：为何仅看pip list不够？

考察点：解释器一致性

### 2. 两个AI项目依赖版本冲突怎么办？

参考回答：各自创建venv，独立声明版本并测试；不盲目升级全局包。

追问：venv能隔离CUDA驱动吗？

考察点：环境边界

### 3. 离线麒麟机器如何安装依赖？

参考回答：在匹配目标系统、架构、Python版本的联网环境下载经批准的wheel及传递依赖，校验后离线安装并pip check。

追问：Windows wheel能直接使用吗？

考察点：离线交付

### 4. pip freeze能否保证部署一致？

参考回答：它是环境快照，不能保证平台、系统库和构建产物一致；记录Python版本和平台，使用可信制品及测试。

追问：如何做哈希校验？

考察点：可复现性

### 5. pip install成功但import失败？

参考回答：检查发行名与导入名差异、解释器路径、同名文件遮蔽以及完整异常栈。

追问：如何查看模块实际路径？

考察点：导入机制

### 6. 升级一个包后FastAPI服务异常怎么办？

参考回答：保留旧环境与依赖快照，在新环境复现并检查冲突，执行接口回归测试后切换。

追问：如何回滚？

考察点：变更管理

### 7. 为什么不提交.venv？

参考回答：体积大且包含平台和绝对路径相关文件；提交依赖声明及部署说明，目标机器重建。

追问：离线制品如何管理？

考察点：版本控制

### 8. pip check通过是否说明应用可用？

参考回答：只检查声明的依赖兼容性，仍需导入测试、单元测试、接口测试及系统依赖检查。

追问：怎样做冒烟测试？

考察点：测试策略

### 9. 企业代理导致证书验证失败怎么办？

参考回答：检查企业批准的代理与CA证书配置，联系管理员，不关闭TLS验证。

追问：如何避免泄露代理凭据？

考察点：供应链安全

### 10. 本地模型已下载，为什么Python还需要依赖？

参考回答：模型权重、推理服务与应用客户端是不同层；应用依赖独立管理，离线运行还需验证所有资源齐备。

追问：如何确认没有外网请求？

考察点：AI架构

## 官方资源
- https://docs.python.org/3/tutorial/venv.html
- https://packaging.python.org/en/latest/guides/installing-using-pip-and-virtual-environments/
- https://docs.python.org/3/library/venv.html
- https://pip.pypa.io/en/stable/cli/pip_download/
## 总结与验收
- [ ] 能区分解释器、pip、包、依赖、venv
- [ ] 创建独立环境并确认解释器路径
- [ ] 能解释requirements与freeze区别
- [ ] 运行自检工具与两个测试
- [ ] 完成至少3道场景题，其余选学
