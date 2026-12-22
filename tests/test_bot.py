import io
import json
import os
import unittest
from unittest.mock import patch

from app.bot import get_reply

AZURE_ENV = {
    "AZURE_OPENAI_ENDPOINT": "https://example.openai.azure.com",
    "AZURE_OPENAI_API_KEY": "test-key",
    "AZURE_OPENAI_DEPLOYMENT": "gpt-4o-mini",
}


class BotReplyTests(unittest.TestCase):
    def test_greeting(self):
        self.assertIn("Hello", get_reply("hi"))

    def test_help(self):
        self.assertIn("joke", get_reply("help"))

    def test_question(self):
        self.assertIn("question", get_reply("What is this?").lower())

    def test_echo_fallback(self):
        self.assertIn("testing 123", get_reply("testing 123"))

    def test_azure_reply_when_configured(self):
        body = json.dumps(
            {"choices": [{"message": {"content": "Azure says hi"}}]}
        ).encode()
        with patch.dict(os.environ, AZURE_ENV), patch(
            "app.bot.urllib.request.urlopen",
            return_value=io.BytesIO(body),
        ):
            self.assertEqual(get_reply("hello there"), "Azure says hi")

    def test_falls_back_to_rules_when_azure_fails(self):
        with patch.dict(os.environ, AZURE_ENV), patch(
            "app.bot.urllib.request.urlopen", side_effect=OSError("down")
        ):
            self.assertIn("Hello", get_reply("hi"))


if __name__ == "__main__":
    unittest.main()
