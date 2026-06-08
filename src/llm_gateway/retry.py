"""Retry logic for llm-gateway.

Provides automatic retry with exponential backoff for LLM API calls.
"""

import time
import logging
from functools import wraps

from llm_gateway.errors import RateLimitError, APIError

logger = logging.getLogger(__name__)


def with_retry(func):
    """Decorator that retries API calls with exponential backoff.

    Uses configuration from the LLMGateway instance:
    - retry_max_attempts: max retry count (default 3)
    - retry_backoff_factor: exponential backoff multiplier (default 2.0)
    """

    @wraps(func)
    def wrapper(self, *args, **kwargs):
        max_attempts = self.config.get("retry_max_attempts", 3)
        backoff_factor = self.config.get("retry_backoff_factor", 2.0)

        last_exception = None

        for attempt in range(1, max_attempts + 1):
            try:
                return func(self, *args, **kwargs)
            except (RateLimitError, APIError) as e:
                last_exception = e
                if attempt < max_attempts:
                    wait = backoff_factor ** (attempt - 1)
                    logger.warning(
                        "API call failed (attempt %d/%d): %s. "
                        "Retrying in %.1fs...",
                        attempt,
                        max_attempts,
                        e,
                        wait,
                    )
                    time.sleep(wait)
                else:
                    logger.error(
                        "API call failed after %d attempts: %s",
                        max_attempts,
                        e,
                    )
                    raise

        raise last_exception  # pragma: no cover

    return wrapper
