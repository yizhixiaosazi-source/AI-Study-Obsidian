import unittest
from pydantic import ValidationError
from main import SearchRequest, search

class TestRequest(unittest.TestCase):
    def test_valid(self):
        r = SearchRequest(query="平面度", top_k=2)
        self.assertEqual(len(search(r)), 2)

    def test_invalid(self):
        for raw in [{"query": " "}, {"query": "a", "top_k": "2"},
                    {"query": "a", "top_k": 21}, {"query": "a", "admin": True},
                    {"query": "a", "mode": "unknown"}, {}]:
            with self.subTest(raw=raw):
                with self.assertRaises(ValidationError):
                    SearchRequest.model_validate(raw)

    def test_independent_lists(self):
        a, b = SearchRequest(query="a"), SearchRequest(query="b")
        a.tags.append("demo")
        self.assertEqual(b.tags, [])

if __name__ == "__main__":
    unittest.main()
