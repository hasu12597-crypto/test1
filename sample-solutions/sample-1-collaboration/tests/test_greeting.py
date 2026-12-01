import unittest

from app.greeting import greeting


class GreetingTest(unittest.TestCase):
    def test_greeting_uses_name(self):
        self.assertEqual(greeting("Codex"), "Hello, Codex!")

    def test_greeting_uses_world_for_blank_name(self):
        self.assertEqual(greeting("  "), "Hello, World!")


if __name__ == "__main__":
    unittest.main()
