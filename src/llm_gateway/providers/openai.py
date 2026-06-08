"""OpenAI provider implementation."""

import logging
from typing import Optional

from llm_gateway.providers import BaseProvider
from llm_gateway.errors import AuthenticationError, RateLimitError, APIError

logger = logging.getLogger(__name__)


class OpenAIProvider(BaseProvider):
    """Provider for OpenAI models (GPT-4, GPT-4o, GPT-3.5, etc.)."""

    name = "openai"

    def is_available(self) -> bool:
        return bool(self.config.get("openai_api_key"))

    def call(
        self,
        model: str,
        prompt: str,
        system_prompt: Optional[str] = None,
        temperature: float = 0.7,
        max_tokens: Optional[int] = None,
        **kwargs,
    ) -> dict:
        from openai import OpenAI

        client = OpenAI(
            api_key=self.config["openai_api_key"],
            organization=self.config.get("openai_organization") or None,
        )

        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})

        params = {
            "model": model,
            "messages": messages,
            "temperature": temperature,
        }
        if max_tokens is not None:
            params["max_tokens"] = max_tokens
        params.update(kwargs)

        try:
            response = client.chat.completions.create(**params)
        except Exception as e:
            error_msg = str(e).lower()
            if "authentication" in error_msg or "invalid" in error_msg:
                raise AuthenticationError(f"OpenAI authentication failed: {e}") from e
            if "rate limit" in error_msg:
                raise RateLimitError(f"OpenAI rate limit exceeded: {e}") from e
            raise APIError(f"OpenAI API error: {e}") from e

        choice = response.choices[0]
        usage = response.usage

        return {
            "text": choice.message.content or "",
            "tokens": {
                "prompt": usage.prompt_tokens if usage else 0,
                "completion": usage.completion_tokens if usage else 0,
                "total": usage.total_tokens if usage else 0,
            },
        }
