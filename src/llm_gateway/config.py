"""Configuration module for llm-gateway.

Loads settings from environment variables and .env files.
"""

import os
from typing import Optional

from dotenv import load_dotenv


def load_config(config: Optional[dict] = None, **kwargs) -> dict:
    """Load configuration from env vars, .env file, and provided overrides.

    Priority (highest wins):
    1. Explicit kwargs passed to load_config
    2. Config dict passed as argument
    3. Environment variables
    4. .env file

    Returns:
        A flat dict with configuration keys
    """
    load_dotenv()

    base = {
        "openai_api_key": os.getenv("OPENAI_API_KEY", ""),
        "openai_organization": os.getenv("OPENAI_ORGANIZATION", ""),
        "anthropic_api_key": os.getenv("ANTHROPIC_API_KEY", ""),
        "ollama_host": os.getenv("OLLAMA_HOST", "http://localhost:11434"),
        "currency": os.getenv("LLM_GATEWAY_CURRENCY", "USD"),
        "log_level": os.getenv("LLM_GATEWAY_LOG_LEVEL", "INFO"),
        "retry_max_attempts": int(os.getenv("LLM_GATEWAY_RETRY_MAX_ATTEMPTS", "3")),
        "retry_backoff_factor": float(os.getenv("LLM_GATEWAY_RETRY_BACKOFF_FACTOR", "2.0")),
    }

    # Optional price per token
    price_str = os.getenv("LLM_GATEWAY_PRICE_PER_TOKEN", "")
    if price_str:
        base["price_per_token"] = float(price_str)
    else:
        base["price_per_token"] = None

    # Merge explicit config
    if config:
        base.update(config)

    # Kwargs override everything
    base.update(kwargs)

    return base
