"""Ollama provider implementation for local models."""

import logging
from typing import Optional

from llm_gateway.providers import BaseProvider
from llm_gateway.errors import APIError

logger = logging.getLogger(__name__)


class OllamaProvider(BaseProvider):
    """Provider for local Ollama models (llama3, mistral, etc.)."""

    name = "ollama"

    def is_available(self) -> bool:
        return True  # Ollama is always available if the host is reachable

    def call(
        self,
        model: str,
        prompt: str,
        system_prompt: Optional[str] = None,
        temperature: float = 0.7,
        max_tokens: Optional[int] = None,
        **kwargs,
    ) -> dict:
        import ollama

        host = self.config.get("ollama_host", "http://localhost:11434")
        client = ollama.Client(host=host)

        options = {"temperature": temperature}
        if max_tokens is not None:
            options["num_predict"] = max_tokens

        try:
            response = client.generate(
                model=model,
                prompt=prompt,
                system=system_prompt or "",
                options=options,
            )
        except Exception as e:
            raise APIError(f"Ollama API error: {e}") from e

        return {
            "text": response.get("response", ""),
            "tokens": {
                "prompt": response.get("prompt_eval_count", 0),
                "completion": response.get("eval_count", 0),
                "total": (response.get("prompt_eval_count", 0) + response.get("eval_count", 0)),
            },
        }
