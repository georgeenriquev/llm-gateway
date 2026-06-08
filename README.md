# llm-gateway

> A unified Python wrapper for multiple LLM providers (OpenAI, Anthropic, Ollama) with a single interface. Designed from day one to evolve into a pay-per-use billing gateway for AI services.

[![Python](https://img.shields.io/badge/python-3.10%2B-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Code style: ruff](https://img.shields.io/badge/code%20style-ruff-000000.svg)](https://github.com/astral-sh/ruff)

---

## ✨ Features

- **Single interface**, multiple providers: OpenAI, Anthropic, Ollama
- **Standardized response**: `.text`, `.model`, `.tokens`, `.duration_ms`, `.cost_estimate`
- **Automatic retry** with exponential backoff
- **Structured logging** for every API call
- **CLI tool**: `llm-gateway call <model> "<prompt>"`
- **Configurable cost estimation** in any currency
- **Optional dependencies** — only install what you need
- **MIT licensed** — free for any use

## 📦 Installation

```bash
# Base installation (no providers)
pip install llm-gateway

# With specific providers
pip install llm-gateway[openai]      # OpenAI support
pip install llm-gateway[anthropic]    # Anthropic support
pip install llm-gateway[ollama]       # Ollama support
pip install llm-gateway[all]          # All providers
```

## 🚀 Quick Start

```python
from llm_gateway import LLMGateway

gw = LLMGateway()

# Call any model with the same interface
response = gw.call("gpt-4", "What is the capital of France?")
print(response.text)
# Paris.

# Or use Anthropic
response = gw.call("claude-sonnet-4-2025-01-01", "What is the capital of France?")
print(response.text)

# Or local models via Ollama
response = gw.call("ollama/llama3", "What is the capital of France?")
print(response.text)
```

### Response object

```python
print(response.text)          # The generated text
print(response.model)         # Model used
print(response.provider)      # Provider name
print(response.tokens)        # {'prompt': 10, 'completion': 20, 'total': 30}
print(response.duration_ms)   # Response time in milliseconds
print(response.cost_estimate) # {'tokens': 30, 'cost_per_token': 2e-06, 'total': 6e-05, 'currency': 'USD'}
```

## 📟 CLI Usage

```bash
# Set your API keys
export OPENAI_API_KEY="sk-..."

# Call a model
llm-gateway call gpt-4 "Hello, world!"

# With options
llm-gateway call claude-sonnet-4-2025-01-01 "Explain quantum computing" --system "You are a physicist" --temperature 0.3
```

## ⚙️ Configuration

Create a `.env` file (see `.env.example`):

```ini
# Required (at least one)
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...
OLLAMA_HOST=http://localhost:11434

# Optional: cost estimation
LLM_GATEWAY_CURRENCY=USD
LLM_GATEWAY_PRICE_PER_TOKEN=0.000002

# Optional: logging
LLM_GATEWAY_LOG_LEVEL=INFO
```

## 🏗️ Project Vision

This project has two stages:

| Stage | Description | Status |
|-------|-------------|--------|
| **1 — Core Library** | Unified wrapper for multiple LLM providers | ✅ Current |
| **1.5 — Extensions** | Streaming, tool calling, multimodal | 🔜 Planned |
| **2 — Pay-per-use Gateway** | Metering, billing API, web service | 🚀 Vision |

### Stage 2 Vision

There is currently no AI service that charges **exactly for what you use** (per generated video, per image, per token) without requiring a monthly subscription. Stage 2 aims to fill that gap with a usage-based billing gateway.

## 🤝 Contributing

Contributions are welcome! Please check the [SPEC](SPEC.md) for the full specification and [TASKS](TASKS.md) for what's being worked on.

1. Fork the repository
2. Create a feature branch
3. Run tests: `pytest`
4. Submit a PR

## 📄 License

MIT — see [LICENSE](LICENSE).

---

*Made by [George Enrique V.](https://github.com/georgeenriquev) — part of the [Zian-Tech](https://github.com/georgeenriquev) ecosystem.*
