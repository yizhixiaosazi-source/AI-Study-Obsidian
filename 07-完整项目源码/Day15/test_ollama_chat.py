"""归档补充测试：模拟 HTTP，不访问本地模型。"""
import io
import runpy
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import Mock, patch
import requests

SCRIPT = Path(__file__).with_name("ollama_chat.py")

class OllamaChatTest(unittest.TestCase):
    def test_success(self):
        response = Mock()
        response.json.return_value = {"message": {"content": "轮廓仪是测量仪器。"}}
        with patch("requests.post", return_value=response) as post, redirect_stdout(io.StringIO()) as output:
            runpy.run_path(str(SCRIPT))
        post.assert_called_once_with("http://127.0.0.1:11434/api/chat", json={
            "model": "deepseek-r1:8b", "messages": [{"role": "user", "content": "请用一句话解释什么是轮廓仪。"}], "stream": False}, timeout=180)
        self.assertEqual(response.method_calls[0][0], "raise_for_status")
        response.json.assert_called_once_with()
        self.assertEqual(output.getvalue().strip(), "轮廓仪是测量仪器。")

    def test_http_failure(self):
        response = Mock()
        response.raise_for_status.side_effect = requests.HTTPError("mock 500")
        with patch("requests.post", return_value=response), self.assertRaises(requests.HTTPError):
            runpy.run_path(str(SCRIPT))
        response.json.assert_not_called()

if __name__ == "__main__":
    unittest.main()
