import unittest
from main import inspect_environment

class EnvironmentTest(unittest.TestCase):
    def test_missing(self):
        result = inspect_environment(["nonexistent-demo-package-xyz123"])
        self.assertIsNone(result["packages"]["nonexistent-demo-package-xyz123"])
    def test_structure(self):
        result = inspect_environment([])
        self.assertIsInstance(result["virtual_env"], bool)
        self.assertTrue(result["executable"])
        self.assertEqual(result["packages"], {})

if __name__ == "__main__":
    unittest.main()
