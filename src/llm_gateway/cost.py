"""Cost estimation for llm-gateway.

Provides token-based cost calculation configurable per currency.
"""

from typing import Optional


def estimate_cost(
    total_tokens: int,
    price_per_token: Optional[float] = None,
    currency: str = "USD",
) -> dict:
    """Estimate the cost of an LLM API call.

    Args:
        total_tokens: Total number of tokens used (prompt + completion)
        price_per_token: Cost per token. If None, returns 0 cost.
        currency: Currency code (default: USD)

    Returns:
        dict with keys: tokens, cost_per_token, total, currency
    """
    if price_per_token is None or total_tokens == 0:
        return {
            "tokens": total_tokens,
            "cost_per_token": 0.0,
            "total": 0.0,
            "currency": currency,
        }

    return {
        "tokens": total_tokens,
        "cost_per_token": price_per_token,
        "total": total_tokens * price_per_token,
        "currency": currency,
    }
