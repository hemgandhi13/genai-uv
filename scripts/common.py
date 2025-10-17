"""Shared configuration and utilities for scripts."""

from __future__ import annotations

import os
from typing import Any

from dotenv import load_dotenv

# Load environment once at module level
load_dotenv()


def get_required_env(key: str) -> str:
    """Get required environment variable or raise clear error."""
    value = os.getenv(key)
    if not value:
        raise SystemExit(f"Error: {key} not set in .env or environment")
    return value


def get_env(key: str, default: str = "") -> str:
    """Get optional environment variable with default."""
    return os.getenv(key, default)


# Common configuration
DEFAULT_HTTP_TIMEOUT = 10
DEFAULT_CLAUDE_MODEL = "claude-3-7-sonnet-latest"
DEFAULT_MAX_TOKENS = 300
