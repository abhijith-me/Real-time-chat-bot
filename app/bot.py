"""Bot reply logic.

V1 is rule-based so the chat works with no API keys. To plug in Azure
OpenAI later, implement `azure_reply()` and set the AZURE_OPENAI_*
environment variables described in the README; `get_reply()` will
prefer it automatically when configured.
"""

import os
import random
import re

GREETINGS = ("hi", "hello", "hey", "salam", "namaste")
JOKES = [
    "Why do programmers prefer dark mode? Because light attracts bugs.",
    "I told my computer I needed a break. Now it won't stop sending me KitKat ads.",
    "Why did the developer go broke? He used up all his cache.",
]


def _rule_based_reply(message: str) -> str:
    text = message.strip().lower()

    if not text:
        return "Say something and I'll reply instantly."
    if any(text == g or text.startswith(g + " ") for g in GREETINGS):
        return "Hello! I'm your real-time chat bot. Ask me for a joke, the time, or type 'help'."
    if "help" in text:
        return "Try: 'joke', 'time', 'who are you', or just chat — I reply in real time over WebSockets."
    if "joke" in text:
        return random.choice(JOKES)
    if "who are you" in text or "your name" in text:
        return "I'm a Python + WebSocket chat bot, v1. Azure OpenAI brain coming soon."
    if "time" in text:
        from datetime import datetime

        return f"It's {datetime.now().strftime('%I:%M %p')} on the server right now."
    if re.search(r"\b(bye|goodbye|see you)\b", text):
        return "Bye for now! The socket stays open whenever you return."
    if text.endswith("?"):
        return "Good question. In v1 I answer with rules; once Azure OpenAI is plugged in, I'll answer properly."
    return f"You said: \"{message.strip()}\" — noted in real time. Type 'help' to see what I can do."


def _azure_configured() -> bool:
    return bool(
        os.getenv("AZURE_OPENAI_ENDPOINT")
        and os.getenv("AZURE_OPENAI_API_KEY")
        and os.getenv("AZURE_OPENAI_DEPLOYMENT")
    )


def azure_reply(message: str) -> str:
    """Placeholder for the Azure OpenAI integration (next step)."""
    raise NotImplementedError("Azure OpenAI reply not implemented yet")


def get_reply(message: str) -> str:
    if _azure_configured():
        try:
            return azure_reply(message)
        except NotImplementedError:
            pass
    return _rule_based_reply(message)
