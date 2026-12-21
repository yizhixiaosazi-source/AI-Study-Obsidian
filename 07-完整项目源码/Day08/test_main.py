import unittest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

class TestAPI(unittest.TestCase):
    def test_root(self):
        self.assertEqual(client.get("/").json(), {"message": "Hello FastAPI"})

    def test_health(self):
        self.assertEqual(client.get("/health").status_code, 200)

    def test_document(self):
        res = client.get("/documents/1")
        self.assertEqual((res.status_code, res.json()["id"]), (200, 1))

    def test_missing_document(self):
        self.assertEqual(client.get("/documents/999").status_code, 404)

    def test_invalid_path(self):
        self.assertEqual(client.get("/documents/abc").status_code, 422)

    def test_query_search(self):
        res = client.get("/search", params={"query": "平面度", "top_k": 1})
        self.assertEqual((res.status_code, res.json()["count"]), (200, 1))

    def test_body_search(self):
        res = client.post("/search", json={"query": "平面度", "top_k": 2})
        self.assertEqual((res.status_code, res.json()["count"]), (200, 2))

    def test_invalid_requests(self):
        for url in ["/search", "/search?query=A&top_k=0", "/search?query=%20"]:
            with self.subTest(url=url):
                self.assertEqual(client.get(url).status_code, 422)
        for data in [{"query": " "}, {"query": "A", "top_k": 11},
                     {"query": "A", "top_k": "2"}, {"query":"A","admin":True}, {}]:
            with self.subTest(data=data):
                self.assertEqual(client.post("/search", json=data).status_code, 422)

if __name__ == "__main__":
    unittest.main()
