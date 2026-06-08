"""Tests for custom exceptions."""

from llm_gateway.errors import (
    LLMGatewayError,
    ProviderNotConfiguredError,
    AuthenticationError,
    ModelNotFoundError,
    RateLimitError,
    APIError,
)


class TestErrors:
    """Test custom exception hierarchy."""

    def test_base_exception(self):
        err = LLMGatewayError("base error")
        assert str(err) == "base error"
        assert isinstance(err, Exception)

    def test_provider_not_configured(self):
        err = ProviderNotConfiguredError("missing key")
        assert isinstance(err, LLMGatewayError)

    def test_authentication_error(self):
        err = AuthenticationError("invalid key")
        assert isinstance(err, LLMGatewayError)

    def test_model_not_found(self):
        err = ModelNotFoundError("unknown model")
        assert isinstance(err, LLMGatewayError)

    def test_rate_limit(self):
        err = RateLimitError("too many requests")
        assert isinstance(err, LLMGatewayError)

    def test_api_error(self):
        err = APIError("server error")
        assert isinstance(err, LLMGatewayError)
