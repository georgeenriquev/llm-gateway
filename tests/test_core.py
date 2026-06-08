"""Tests for the core LLMGateway class."""

import pytest
from llm_gateway import LLMGateway, LLMResponse
from llm_gateway.errors import ModelNotFoundError
from llm_gateway.cost import estimate_cost


class TestLLMResponse:
    """Test the LLMResponse dataclass."""

    def test_basic_response(self):
        response = LLMResponse(
            text="Hello!",
            model="gpt-4",
            provider="openai",
        )
        assert response.text == "Hello!"
        assert response.model == "gpt-4"
        assert response.provider == "openai"
        assert response.tokens == {"prompt": 0, "completion": 0, "total": 0}
        assert response.duration_ms == 0.0
        assert response.cost_estimate["total"] == 0.0
        assert response.cost_estimate["currency"] == "USD"

    def test_response_with_tokens(self):
        response = LLMResponse(
            text="Test",
            model="gpt-4",
            provider="openai",
            tokens={"prompt": 10, "completion": 20, "total": 30},
            duration_ms=150.0,
        )
        assert response.tokens["total"] == 30
        assert response.duration_ms == 150.0


class TestCostEstimation:
    """Test cost estimation logic."""

    def test_no_price_configured(self):
        cost = estimate_cost(100, price_per_token=None)
        assert cost["total"] == 0.0
        assert cost["currency"] == "USD"

    def test_with_price(self):
        cost = estimate_cost(1000, price_per_token=0.000002, currency="USD")
        assert cost["total"] == 0.002
        assert cost["currency"] == "USD"

    def test_custom_currency(self):
        cost = estimate_cost(500, price_per_token=0.0001, currency="PEN")
        assert cost["total"] == 0.05
        assert cost["currency"] == "PEN"

    def test_zero_tokens(self):
        cost = estimate_cost(0, price_per_token=0.000002)
        assert cost["total"] == 0.0


class TestModelResolution:
    """Test model-to-provider resolution."""

    def setup_method(self):
        self.gw = LLMGateway()

    def test_openai_model(self):
        provider, model = self.gw._resolve_provider("gpt-4")
        assert provider == "openai"
        assert model == "gpt-4"

    def test_anthropic_model(self):
        provider, model = self.gw._resolve_provider("claude-sonnet-4-2025-01-01")
        assert provider == "anthropic"
        assert model == "claude-sonnet-4-2025-01-01"

    def test_explicit_prefix(self):
        provider, model = self.gw._resolve_provider("openai/gpt-4")
        assert provider == "openai"
        assert model == "gpt-4"

        provider, model = self.gw._resolve_provider("anthropic/claude-3")
        assert provider == "anthropic"
        assert model == "claude-3"

        provider, model = self.gw._resolve_provider("ollama/llama3")
        assert provider == "ollama"
        assert model == "llama3"

    def test_unknown_model(self):
        with pytest.raises(ModelNotFoundError):
            self.gw._resolve_provider("nonexistent-model-xyz")


class TestUnconfiguredProvider:
    """Test behavior when providers are not configured."""

    def test_no_config_raises_error(self):
        gw = LLMGateway()
        with pytest.raises(Exception):
            gw.call("gpt-4", "Hello")
