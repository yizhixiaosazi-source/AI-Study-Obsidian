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
