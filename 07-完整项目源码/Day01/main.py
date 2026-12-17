import json
from copy import deepcopy

def add_message(messages, role, content):
    if role not in ("system", "user", "assistant"):
        raise ValueError("非法角色")
    if not isinstance(content, str) or not content.strip():
        raise ValueError("空消息")
    messages.append({"role": role, "content": content})

def recent(messages, limit):
    if limit <= 0:
        raise ValueError("limit必须为正")
    return deepcopy(messages[-limit:])

def build_request(messages, model="local-model"):
    return json.dumps({"model": model, "messages": recent(messages, 4)},
                      ensure_ascii=False)

if __name__ == "__main__":
    history = []
    add_message(history, "user", "平面度如何检测？")
    add_message(history, "assistant", "请提供模拟检测规程。")
    snapshot = recent(history, 1)
    snapshot[0]["content"] = "修改"
    assert history[-1]["content"] != "修改"
    assert len(json.loads(build_request(history))["messages"]) == 2
    print(build_request(history))
