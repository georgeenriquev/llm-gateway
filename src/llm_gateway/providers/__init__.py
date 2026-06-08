"""Provider abstraction layer for llm-gateway."""

from typing import Optional

from llm_gateway.errors import ProviderNotFoundError


class BaseProvider:
    """Abstract base class for all LLM providers.

    Each provider must implement call() and is_available().
    """

    name: str = "base"

    def __init__(self, config: dict):
        self.config = config

    def call(self, model: str, prompt: str, **kwargs) -> dict:
        """Send a prompt to the provider and return the response.

        Returns:
            dict with keys: text, tokens (dict with prompt, completion, total),
            and any provider-specific metadata
        """
        raise NotImplementedError

    def is_available(self) -> bool:
        """Check if this provider is configured and ready to use."""
        return False


def get_provider(name: str) -> Optional[type[BaseProvider]]:
    """Get a provider class by name.

    Returns None if the provider SDK is not installed.
    """
    providers = {
        "openai": _try_import_openai,
        "anthropic": _try_import_anthropic,
        "ollama": _try_import_ollama,
    }

    loader = providers.get(name)
    if loader is None:
        return None

    return loader()


def _try_import_openai() -> Optional[type[BaseProvider]]:
    try:
        from llm_gateway.providers.openai import OpenAIProvider

        return OpenAIProvider
    except ImportError:
        return None


def _try_import_anthropic() -> Optional[type[BaseProvider]]:
    try:
        from llm_gateway.providers.anthropic import AnthropicProvider

        return AnthropicProvider
    except ImportError:
        return None


def _try_import_ollama() -> Optional[type[BaseProvider]]:
    try:
        from llm_gateway.providers.ollama import OllamaProvider

        return OllamaProvider
    except ImportError:
        return None
