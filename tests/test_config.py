"""Tests for configuration module."""

import os
from llm_gateway.config import load_config


class TestConfig:
    """Test configuration loading."""

    def test_default_config(self):
        config = load_config()
        assert config["currency"] == "USD"
        assert config["log_level"] == "INFO"
        assert config["ollama_host"] == "http://localhost:11434"
        assert config["price_per_token"] is None

    def test_custom_config_overrides(self):
        config = load_config({"openai_api_key": "test-key"})
        assert config["openai_api_key"] == "test-key"

    def test_kwargs_override(self):
        config = load_config(currency="PEN", log_level="DEBUG")
        assert config["currency"] == "PEN"
        assert config["log_level"] == "DEBUG"

    def test_env_vars_override_defaults(self, monkeypatch):
        monkeypatch.setenv("LLM_GATEWAY_CURRENCY", "EUR")
        config = load_config()
        assert config["currency"] == "EUR"
