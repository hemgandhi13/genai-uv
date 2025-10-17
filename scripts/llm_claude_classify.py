from __future__ import annotations

import os

from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("ANTHROPIC_API_KEY")
if not api_key:
    raise SystemExit("Set ANTHROPIC_API_KEY in .env or environment first.")

client = Anthropic(api_key=api_key)

SYSTEM = (
    "You are a strict classifier. Given a short text, output exactly one label: "
    "'summary', 'question', or 'task'.\n"
    "- 'summary': statements that condense or explain content.\n"
    "- 'question': asks for information or clarification.\n"
    "- 'task': contains an instruction, request, or action item."
)


def classify(text: str) -> str:
    msg = client.messages.create(
        model="claude-3-7-sonnet-latest",
        max_tokens=50,
        system=SYSTEM,
        messages=[{"role": "user", "content": f"Text: {text}\nLabel only:"}],
    )
    # Extract text blocks and normalize
    out = (
        "".join(block.text for block in msg.content if block.type == "text")
        .strip()
        .lower()
    )
    # keep it robust against variants like `"Label: task"`
    for label in ("summary", "question", "task"):
        if label in out:
            return label
    return "summary"


if __name__ == "__main__":
    samples = [
        "Can you explain how uv creates virtual environments?",
        "Implement a CLI that pings a URL and prints latency.",
        "This script filters a CSV by age and saves the results.",
    ]
    for s in samples:
        print(f"[{classify(s)}] {s}")
