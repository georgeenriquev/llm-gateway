"""Custom exceptions for llm-gateway."""


class LLMGatewayError(Exception):
    """Base exception for all llm-gateway errors."""


class ProviderNotConfiguredError(LLMGatewayError):
    """Raised when a provider is not configured (missing API keys, etc.)."""


class AuthenticationError(LLMGatewayError):
    """Raised when API authentication fails (invalid key, expired, etc.)."""


class ModelNotFoundError(LLMGatewayError):
    """Raised when a model is not recognized by the registry."""


class ProviderNotFoundError(LLMGatewayError):
    """Raised when a provider module is not installed."""


class RateLimitError(LLMGatewayError):
    """Raised when the provider returns a rate limit error."""


class APIError(LLMGatewayError):
    """Raised when the provider API returns an unexpected error."""
