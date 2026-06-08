"""Model registry mapping model names to their providers."""

MODEL_REGISTRY = {
    # OpenAI models
    "gpt-4": "openai",
    "gpt-4o": "openai",
    "gpt-4o-mini": "openai",
    "gpt-3.5-turbo": "openai",
    "gpt-4-turbo": "openai",
    "gpt-4-vision-preview": "openai",
    # Anthropic models
    "claude-opus-4-2025-01-01": "anthropic",
    "claude-sonnet-4-2025-01-01": "anthropic",
    "claude-haiku-4-2025-01-01": "anthropic",
    "claude-opus-4-20250514": "anthropic",
    "claude-sonnet-4-20250514": "anthropic",
    "claude-haiku-4-20250514": "anthropic",
}
