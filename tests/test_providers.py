"""Tests for provider abstraction layer."""

from unittest.mock import patch, MagicMock
from llm_gateway.providers import get_provider, BaseProvider


class TestBaseProvider:
    """Test BaseProvider abstract class."""

    def test_base_not_available(self):
        provider = BaseProvider({})
        assert provider.is_available() is False

    def test_base_call_raises(self):
        provider = BaseProvider({})
        with pytest.raises(NotImplementedError):
            provider.call("model", "prompt")

    def test_base_name(self):
        provider = BaseProvider({})
        assert provider.name == "base"


class TestProviderResolution:
    """Test provider class resolution."""

    def test_unknown_provider_returns_none(self):
        assert get_provider("nonexistent") is None


import pytest
