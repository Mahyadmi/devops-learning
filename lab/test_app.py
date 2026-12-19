import unittest
from app import response


class RouteTests(unittest.TestCase):
    def test_health(self):
        self.assertEqual(response("/health", "preview"), (200, "ok"))

    def test_message(self):
        self.assertEqual(response("/", "welcome"), (200, "welcome"))

    def test_missing(self):
        self.assertEqual(response("/missing", "hello"), (404, "missing"))
