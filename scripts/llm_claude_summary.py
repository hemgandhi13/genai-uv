from __future__ import annotations

import os
from textwrap import dedent

from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("ANTHROPIC_API_KEY")
if not api_key:
    raise SystemExit("Set ANTHROPIC_API_KEY in .env or environment")

client = Anthropic(api_key=api_key)

ARTICLE = dedent(
    """
Australia is accelerating AI adoption across industries. Startups and enterprises are piloting
LLM-powered assistants for customer support and analytics. Key challenges include data privacy,
safety, and measurable ROI. Teams that start small, track metrics, and iterate rapidly tend to
reach value faster than those attempting "big bang" deployments.
"""
).strip()

prompt = f"Summarise the following in 3 crisp bullet points:\\n\\n{ARTICLE}"

msg = client.messages.create(
    model="claude-3-7-sonnet-latest",
    max_tokens=300,
    messages=[{"role": "user", "content": prompt}],
)

print("\\n".join(block.text for block in msg.content if block.type == "text"))
