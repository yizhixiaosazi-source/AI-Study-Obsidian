import json
import threading
import unittest
from http.client import HTTPConnection
from http.server import ThreadingHTTPServer
from server import Handler

class TestHTTP(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        cls.worker = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.worker.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.worker.join()

    def request(self, method, path, body=None, content_type="application/json"):
        conn = HTTPConnection("127.0.0.1", self.server.server_port, timeout=3)
        try:
            conn.request(method, path, body=body, headers={"Content-Type": content_type})
            res = conn.getresponse()
            return res.status, json.loads(res.read())
        finally:
            conn.close()

    def test_health(self):
        self.assertEqual(self.request("GET", "/health"), (200, {"status": "ok"}))

    def test_documents(self):
        status, data = self.request("GET", "/documents?keyword=%E5%B9%B3%E9%9D%A2%E5%BA%A6")
        self.assertEqual(status, 200)
        self.assertEqual(len(data["results"]), 2)

    def test_search(self):
        status, data = self.request("POST", "/search", json.dumps({"query": "平面度", "top_k": 1}))
        self.assertEqual((status, data["count"]), (200, 1))

    def test_no_match(self):
        status, data = self.request("POST", "/search", '{"query":"XYZ"}')
        self.assertEqual((status, data["count"]), (200, 0))

    def test_json_error(self):
        self.assertEqual(self.request("POST", "/search", "{")[0], 400)

    def test_validation(self):
        for data in [{"query": " "}, {"query": "A", "top_k": 0}, {"query":"A", "top_k":"3"}, {}]:
            with self.subTest(data=data):
                self.assertEqual(self.request("POST", "/search", json.dumps(data))[0], 422)

    def test_media_type(self):
        self.assertEqual(self.request("POST", "/search", "hello", "text/plain")[0], 415)

    def test_not_found(self):
        self.assertEqual(self.request("GET", "/missing")[0], 404)

if __name__ == "__main__":
    unittest.main()
