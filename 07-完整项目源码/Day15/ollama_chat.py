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
