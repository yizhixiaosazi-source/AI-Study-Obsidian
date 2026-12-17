from abc import ABC, abstractmethod
from copy import deepcopy
from decimal import Decimal

class ChatSession:
    def __init__(self, session_id):
        self.session_id = session_id
        self._messages = []
    def add(self, role, content):
        if role not in ("user", "assistant") or not content.strip():
            raise ValueError("非法消息")
        self._messages.append({"role": role, "content": content})
    @property
    def count(self):
        return len(self._messages)
    def recent(self, limit=4):
        if limit <= 0:
            raise ValueError("limit必须为正")
        return deepcopy(self._messages[-limit:])

class InspectionTool(ABC):
    @abstractmethod
    def run(self, value, tolerance):
        pass

class UpperLimitTool(InspectionTool):
    def run(self, value, tolerance):
        v, t = Decimal(str(value)), Decimal(str(tolerance))
        if not v.is_finite() or not t.is_finite() or min(v,t)<0:
            raise ValueError("非法数据")
        return {"passed": v <= t, "margin": str(t-v)}

class InspectionAssistant:
    def __init__(self, session, tool):
        self.session, self.tool = session, tool
    def inspect(self, value, tolerance):
        result = self.tool.run(value, tolerance)
        self.session.add("user", f"{value}/{tolerance}")
        self.session.add("assistant", "合格" if result["passed"] else "不合格")
        return result

if __name__ == "__main__":
    a, b = ChatSession("a"), ChatSession("b")
    agent = InspectionAssistant(a, UpperLimitTool())
    assert agent.inspect("0.025", "0.025")["passed"]
    assert not agent.inspect("0.032", "0.030")["passed"]
    assert a.count == 4 and b.count == 0
    print(a.recent())
