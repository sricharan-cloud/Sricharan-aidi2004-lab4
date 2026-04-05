import unittest
from app import greet, farewell

class TestApp(unittest.TestCase):
    def test_greet(self):
        result = greet("Sricharan")
        self.assertIn("Sricharan", result)

    def test_farewell(self):
        result = farewell("Sricharan")
        self.assertIn("Sricharan", result)

if __name__ == "__main__":
    unittest.main()