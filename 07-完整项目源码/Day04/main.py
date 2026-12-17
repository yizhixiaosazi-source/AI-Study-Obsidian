import json
import os
import tempfile
from pathlib import Path

class ChatSession:
    def __init__(self, session_id):
        if not isinstance(session_id, str) or not session_id.strip():
            raise ValueError("非法会话ID")
        self.session_id = session_id
        self.messages = []
    def add(self, role, content):
        if role not in ("user", "assistant", "system"):
            raise ValueError("非法角色")
        if not isinstance(content, str) or not content.strip():
            raise ValueError("非法内容")
        self.messages.append({"role": role, "content": content})
    def save(self, path):
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = None
        try:
            with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8",
                    dir=path.parent, delete=False) as f:
                tmp = Path(f.name)
                json.dump({"version":1, "session_id":self.session_id,
                           "messages":self.messages}, f,
                          ensure_ascii=False, indent=2, allow_nan=False)
                f.flush()
                os.fsync(f.fileno())
            os.replace(tmp, path)
        finally:
            if tmp is not None and tmp.exists():
                tmp.unlink()
    @classmethod
    def load(cls, path):
        with Path(path).open(encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, dict) or data.get("version") != 1:
            raise ValueError("不支持的会话格式")
        if not isinstance(data.get("messages"), list):
            raise ValueError("messages必须为列表")
        session = cls(data.get("session_id"))
        for item in data["messages"]:
            if not isinstance(item, dict):
                raise ValueError("非法消息结构")
            session.add(item.get("role"), item.get("content"))
        return session

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / "session.json"
        session = ChatSession("demo")
        session.add("user", "模拟平面度检测")
        session.add("assistant", "请提供模拟测量值")
        session.save(path)
        restored = ChatSession.load(path)
        assert restored.messages == session.messages
        path.write_text("{bad", encoding="utf-8")
        try:
            ChatSession.load(path)
        except json.JSONDecodeError:
            print("正确识别损坏文件")
        else:
            raise AssertionError("应报告损坏")
        try:
            ChatSession.load(Path(directory) / "missing.json")
        except FileNotFoundError:
            print("正确识别缺失文件")
        else:
            raise AssertionError("应报告缺失")
        print("会话恢复测试完成")
