"""Core module for llm-gateway.

Provides the main LLMGateway class that unifies multiple LLM providers.
"""

import time
import logging
from typing import Any, Optional
from dataclasses import dataclass, field

from llm_gateway.config import load_config
from llm_gateway.errors import ProviderNotConfiguredError, ModelNotFoundError
from llm_gateway.providers import get_provider
from llm_gateway.retry import with_retry
from llm_gateway.logging import setup_logging


@dataclass
class LLMResponse:
    """Standardized response from any LLM provider."""

    text: str
    model: str
    provider: str
    tokens: dict = field(default_factory=lambda: {"prompt": 0, "completion": 0, "total": 0})
    duration_ms: float = 0.0
    cost_estimate: Optional[dict] = None
    raw: Any = None

    def __post_init__(self):
        if self.cost_estimate is None:
            self.cost_estimate = {
                "tokens": self.tokens.get("total", 0),
                "cost_per_token": 0.0,
                "total": 0.0,
                "currency": "USD",
            }


class LLMGateway:
    """Unified gateway for multiple LLM providers.

    Example:
        >>> gw = LLMGateway()
        >>> response = gw.call("gpt-4", "Hello!")
        >>> print(response.text)
    """

    def __init__(self, config: Optional[dict] = None, **kwargs):
        self.config = load_config(config, **kwargs)
        setup_logging(self.config.get("log_level", "INFO"))
        self.logger = logging.getLogger(__name__)

    def _resolve_provider(self, model: str) -> tuple[str, str]:
        """Determine provider and model name from a model string.

        Supports formats:
        - "gpt-4" -> ("openai", "gpt-4")
        - "claude-sonnet-4-2025-01-01" -> ("anthropic", "claude-sonnet-4-2025-01-01")
        - "ollama/llama3" -> ("ollama", "llama3")
        - "openai/gpt-4" -> explicit provider prefix
        """
        from llm_gateway.models import MODEL_REGISTRY

        # Explicit provider prefix: "openai/gpt-4", "anthropic/claude-3", "ollama/llama3"
        if "/" in model and model.split("/")[0] in ("openai", "anthropic", "ollama"):
            provider_name, model_name = model.split("/", 1)
            return provider_name, model_name

        # Look up in registry
        if model in MODEL_REGISTRY:
            return MODEL_REGISTRY[model], model

        # Fallback: heuristic detection
        model_lower = model.lower()
        if model_lower.startswith("gpt") or model_lower.startswith("text-davinci"):
            return "openai", model
        if model_lower.startswith("claude"):
            return "anthropic", model
        if model_lower.startswith("ollama/"):
            return "ollama", model[7:]

        raise ModelNotFoundError(
            f"Model '{model}' not recognized. "
            "Use explicit prefix (openai/..., anthropic/..., ollama/...) "
            "or add it to the model registry."
        )

    @with_retry
    def call(
        self,
        model: str,
        prompt: str,
        system_prompt: Optional[str] = None,
        temperature: float = 0.7,
        max_tokens: Optional[int] = None,
        **kwargs,
    ) -> LLMResponse:
        """Send a prompt to any supported LLM model.

        Args:
            model: Model identifier (e.g. "gpt-4", "claude-sonnet-4-2025-01-01", "ollama/llama3")
            prompt: User prompt text
            system_prompt: Optional system message
            temperature: Model temperature (0.0-2.0)
            max_tokens: Maximum tokens in response
            **kwargs: Additional provider-specific options

        Returns:
            LLMResponse with standardized fields

        Raises:
            ProviderNotConfiguredError: If the provider has no valid credentials
            ModelNotFoundError: If the model is not recognized
        """
        provider_name, resolved_model = self._resolve_provider(model)
        provider_cls = get_provider(provider_name)

        if provider_cls is None:
            raise ProviderNotConfiguredError(
                f"Provider '{provider_name}' is not installed. "
                f"Install it with: pip install llm-gateway[{provider_name}]"
            )

        provider = provider_cls(self.config)

        if not provider.is_available():
            raise ProviderNotConfiguredError(
                f"Provider '{provider_name}' is not configured. "
                f"Set the required environment variables (see .env.example)."
            )

        start = time.time()
        raw_response = provider.call(
            model=resolved_model,
            prompt=prompt,
            system_prompt=system_prompt,
            temperature=temperature,
            max_tokens=max_tokens,
            **kwargs,
        )
        duration_ms = (time.time() - start) * 1000

        response = LLMResponse(
            text=raw_response.get("text", ""),
            model=resolved_model,
            provider=provider_name,
            tokens=raw_response.get("tokens", {"prompt": 0, "completion": 0, "total": 0}),
            duration_ms=duration_ms,
            raw=raw_response,
        )

        # Calculate cost estimate if configured
        price_per_token = self.config.get("price_per_token")
        currency = self.config.get("currency", "USD")
        if price_per_token and response.tokens["total"] > 0:
            total_cost = response.tokens["total"] * price_per_token
            response.cost_estimate = {
                "tokens": response.tokens["total"],
                "cost_per_token": price_per_token,
                "total": total_cost,
                "currency": currency,
            }

        self.logger.info(
            "LLM call: model=%s provider=%s tokens=%d duration=%.0fms",
            resolved_model,
            provider_name,
            response.tokens["total"],
            response.duration_ms,
        )

        return response

    def stream(
        self,
        model: str,
        prompt: str,
        system_prompt: Optional[str] = None,
        temperature: float = 0.7,
        max_tokens: Optional[int] = None,
        **kwargs,
    ):
        """Stream a response from any supported LLM model.

        NOTE: Streaming is not fully implemented in v0.1.0.
        It will be available in a future release.

        Args:
            model: Model identifier
            prompt: User prompt text
            system_prompt: Optional system message
            temperature: Model temperature
            max_tokens: Maximum tokens in response
            **kwargs: Additional provider-specific options

        Yields:
            Text chunks as they arrive from the provider
        """
        raise NotImplementedError(
            "Streaming is not yet implemented in v0.1.0. "
            "It will be available in a future release."
        )
