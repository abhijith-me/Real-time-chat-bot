"""Bot reply logic.

Rule-based replies keep the chat working with no API keys. When the
AZURE_OPENAI_* environment variables described in the README are set,
`get_reply()` asks Azure OpenAI first and falls back to the rules if
Azure is unreachable or returns something unexpected, so the chat
never breaks because of the AI call.
"""

import json
import os
import random
import re
import urllib.parse
import urllib.request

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
    """Ask the configured Azure OpenAI deployment for a reply.

    Uses the chat-completions REST API directly, so no extra package
    is needed. Raises on any problem; `get_reply()` catches that and
    falls back to the rule-based reply.
    """
    endpoint = os.environ["AZURE_OPENAI_ENDPOINT"].rstrip("/")
    deployment = urllib.parse.quote(os.environ["AZURE_OPENAI_DEPLOYMENT"])
    api_version = os.getenv("AZURE_OPENAI_API_VERSION", "2024-10-21")
    url = (
        f"{endpoint}/openai/deployments/{deployment}"
        f"/chat/completions?api-version={api_version}"
    )
    payload = json.dumps(
        {
            "messages": [
                {
                    "role": "system",
                    "content": (
                        "You are a friendly real-time chat bot. "
                        "Keep replies short and conversational."
                    ),
                },
                {"role": "user", "content": message},
            ],
            "max_tokens": 300,
        }
    ).encode("utf-8")
    request = urllib.request.Request(
        url,
        data=payload,
        headers={
            "Content-Type": "application/json",
            "api-key": os.environ["AZURE_OPENAI_API_KEY"],
        },
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        data = json.loads(response.read().decode("utf-8"))
    reply = data["choices"][0]["message"]["content"].strip()
    if not reply:
        raise ValueError("Azure OpenAI returned an empty reply")
    return reply


def get_reply(message: str) -> str:
    if _azure_configured():
        try:
            return azure_reply(message)
        except Exception:
            pass  # Azure hiccup: rules keep the chat alive.
    return _rule_based_reply(message)
