import json
import os
from pathlib import Path
from textwrap import shorten
from typing import List
from urllib.error import URLError
from urllib.request import Request, urlopen


def _load_dotenv_like_file() -> None:
    env_path = Path(__file__).resolve().parents[2] / ".env"
    if not env_path.exists():
        return

    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key and key not in os.environ:
            os.environ[key] = value


_load_dotenv_like_file()


def generate_answer(message: str, context: List[dict], style: str) -> str:
    ollama_host = os.getenv("OLLAMA_HOST", "http://localhost:11434").rstrip("/")
    model = os.getenv("OLLAMA_MODEL", "llama2")

    try:
        payload = json.dumps(
            {
                "model": model,
                "messages": [
                    {"role": "system", "content": _build_instructions(style)},
                    {"role": "user", "content": _build_input(message, context)},
                ],
                "stream": False,
            }
        ).encode("utf-8")
        request = Request(
            f"{ollama_host}/api/chat",
            data=payload,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urlopen(request, timeout=60) as response:
            raw_response = response.read().decode("utf-8")
        data = json.loads(raw_response)
        answer_text = data.get("message", {}).get("content", "").strip()
        if answer_text:
            return answer_text
    except (URLError, TimeoutError, json.JSONDecodeError, OSError, KeyError) as error:
        return f"Llama 2 error: {error}\n\n" + fallback_answer(message, context, style)

    return fallback_answer(message, context, style)


def fallback_answer(message: str, context: List[dict], style: str) -> str:
    context_text = " ".join(item["content"] for item in context)[:500]
    base = f"You asked: {message.strip()}\n\n"
    if context:
        base += f"Relevant project notes: {shorten(context_text, width=220, placeholder='...')}\n\n"
    else:
        base += "I did not find a strong knowledge-base match, so I am answering from the app logic.\n\n"

    if style == "detailed":
        base += "This app uses a simple retrieval step, a response generator, and an API route that the UI calls.\n"
    elif style == "teacher":
        base += "Think of it like this: the UI sends a question, the backend finds helpful notes, and the answer is assembled clearly.\n"
    else:
        base += "Short answer: this app is designed to be simple, clean, and easy to explain.\n"

    return base.strip()


def _build_instructions(style: str) -> str:
    base = (
        "You are a friendly chatbot for a beginner AI project. "
        "Use simple, clear language and answer the user's question directly. "
        "If relevant project notes are provided, use them as helpful context."
    )

    if style == "detailed":
        return base + " Give a fuller explanation with a little more detail."
    if style == "teacher":
        return base + " Explain step by step in a teacher-like tone."
    return base + " Keep the answer short and easy to understand."


def _build_input(message: str, context: List[dict]) -> str:
    notes = "\n".join(
        f"- {item['title']}: {shorten(item['content'].replace('\\n', ' '), width=250, placeholder='...')}"
        for item in context
    )
    if not notes:
        notes = "No matching notes were found in the knowledge base."

    return (
        f"User message:\n{message.strip()}\n\n"
        f"Relevant notes:\n{notes}\n\n"
        "Answer the user naturally like a real chatbot."
    )
