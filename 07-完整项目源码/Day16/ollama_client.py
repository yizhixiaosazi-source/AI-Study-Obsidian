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
