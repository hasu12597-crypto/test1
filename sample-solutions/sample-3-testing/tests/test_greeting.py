import unittest

from app.greeting import greeting


class GreetingTest(unittest.TestCase):
    def test_greeting_not_empty(self):
        self.assertTrue(greeting("Codex"))

    def test_greeting_contains_name(self):
        self.assertIn("Wrong", greeting("Wrong"))


if __name__ == "__main__":
    unittest.main()
