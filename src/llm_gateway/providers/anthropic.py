"""Anthropic provider implementation."""

import logging
from typing import Optional

from llm_gateway.providers import BaseProvider
from llm_gateway.errors import AuthenticationError, RateLimitError, APIError

logger = logging.getLogger(__name__)


class AnthropicProvider(BaseProvider):
    """Provider for Anthropic models (Claude Opus, Sonnet, Haiku)."""

    name = "anthropic"

    def is_available(self) -> bool:
        return bool(self.config.get("anthropic_api_key"))

    def call(
        self,
        model: str,
        prompt: str,
        system_prompt: Optional[str] = None,
        temperature: float = 0.7,
        max_tokens: Optional[int] = None,
        **kwargs,
    ) -> dict:
        from anthropic import Anthropic

        client = Anthropic(api_key=self.config["anthropic_api_key"])

        params = {
            "model": model,
            "max_tokens": max_tokens or 1024,
            "temperature": temperature,
            "messages": [{"role": "user", "content": prompt}],
        }
        if system_prompt:
            params["system"] = system_prompt
        params.update(kwargs)

        try:
            response = client.messages.create(**params)
        except Exception as e:
            error_msg = str(e).lower()
            if "authentication" in error_msg or "invalid" in error_msg:
                raise AuthenticationError(f"Anthropic authentication failed: {e}") from e
            if "rate limit" in error_msg:
                raise RateLimitError(f"Anthropic rate limit exceeded: {e}") from e
            raise APIError(f"Anthropic API error: {e}") from e

        content_text = ""
        for block in response.content:
            if hasattr(block, "text"):
                content_text += block.text

        usage = response.usage

        return {
            "text": content_text,
            "tokens": {
                "prompt": usage.input_tokens if usage else 0,
                "completion": usage.output_tokens if usage else 0,
                "total": (usage.input_tokens + usage.output_tokens) if usage else 0,
            },
        }
