import unittest

from app.bot import get_reply


class BotReplyTests(unittest.TestCase):
    def test_greeting(self):
        self.assertIn("Hello", get_reply("hi"))

    def test_help(self):
        self.assertIn("joke", get_reply("help"))

    def test_question(self):
        self.assertIn("question", get_reply("What is this?").lower())

    def test_echo_fallback(self):
        self.assertIn("testing 123", get_reply("testing 123"))


if __name__ == "__main__":
    unittest.main()
