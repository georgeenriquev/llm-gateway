# llm-gateway

> Un wrapper unificado en Python para múltiples proveedores de LLM (OpenAI, Anthropic, Ollama) con una sola interfaz. Diseñado desde el día uno para evolucionar hacia un gateway de facturación por uso para servicios de IA.

[![Python](https://img.shields.io/badge/python-3.10%2B-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Code style: ruff](https://img.shields.io/badge/code%20style-ruff-000000.svg)](https://github.com/astral-sh/ruff)

---

## ✨ Características

- **Una sola interfaz**, múltiples proveedores: OpenAI, Anthropic, Ollama
- **Respuesta estandarizada**: `.text`, `.model`, `.tokens`, `.duration_ms`, `.cost_estimate`
- **Reintento automático** con backoff exponencial
- **Logging estructurado** para cada llamada a la API
- **CLI**: `llm-gateway call <modelo> "<prompt>"`
- **Estimación de costos configurable** en cualquier moneda
- **Dependencias opcionales** — instala solo lo que necesitas
- **Licencia MIT** — uso libre para cualquier propósito

## 📦 Instalación

```bash
# Instalación base (sin proveedores)
pip install llm-gateway

# Con proveedores específicos
pip install llm-gateway[openai]      # Soporte OpenAI
pip install llm-gateway[anthropic]   # Soporte Anthropic
pip install llm-gateway[ollama]      # Soporte Ollama
pip install llm-gateway[all]         # Todos los proveedores
```

## 🚀 Inicio rápido

```python
from llm_gateway import LLMGateway

gw = LLMGateway()

# Llama a cualquier modelo con la misma interfaz
respuesta = gw.call("gpt-4", "¿Cuál es la capital de Francia?")
print(respuesta.text)
# París.

# O usa Anthropic
respuesta = gw.call("claude-sonnet-4-2025-01-01", "¿Cuál es la capital de Francia?")
print(respuesta.text)

# O modelos locales vía Ollama
respuesta = gw.call("ollama/llama3", "¿Cuál es la capital de Francia?")
print(respuesta.text)
```

### Objeto de respuesta

```python
print(respuesta.text)          # El texto generado
print(respuesta.model)         # Modelo utilizado
print(respuesta.provider)      # Nombre del proveedor
print(respuesta.tokens)        # {'prompt': 10, 'completion': 20, 'total': 30}
print(respuesta.duration_ms)   # Tiempo de respuesta en milisegundos
print(respuesta.cost_estimate) # {'tokens': 30, 'cost_per_token': 2e-06, 'total': 6e-05, 'currency': 'USD'}
```

## 📟 Uso desde CLI

```bash
# Configura tus API keys
export OPENAI_API_KEY="sk-..."

# Llama a un modelo
llm-gateway call gpt-4 "¡Hola, mundo!"

# Con opciones
llm-gateway call claude-sonnet-4-2025-01-01 "Explica la computación cuántica" --system "Eres un físico" --temperature 0.3
```

## ⚙️ Configuración

Crea un archivo `.env` (ver `.env.example`):

```ini
# Requerido (al menos uno)
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...
OLLAMA_HOST=http://localhost:11434

# Opcional: estimación de costos
LLM_GATEWAY_CURRENCY=USD
LLM_GATEWAY_PRICE_PER_TOKEN=0.000002

# Opcional: logging
LLM_GATEWAY_LOG_LEVEL=INFO
```

## 🏗️ Visión del proyecto

Este proyecto tiene dos etapas:

| Etapa | Descripción | Estado |
|-------|-------------|--------|
| **1 — Librería base** | Wrapper unificado para múltiples proveedores LLM | ✅ Actual |
| **1.5 — Extensiones** | Streaming, tool calling, multimodal | 🔜 Planeado |
| **2 — Gateway de pago por uso** | Medición, facturación, API web | 🚀 Visión |

### Visión Etapa 2

Actualmente no existe un servicio de IA que cobre **exactamente por lo que usas** (por video generado, por imagen, por token) sin requerir una suscripción mensual. La Etapa 2 apunta directamente a llenar ese vacío.

## 🤝 Cómo contribuir

¡Las contribuciones son bienvenidas! Revisa la [SPEC](SPEC.md) para la especificación completa y [TASKS](TASKS.md) para ver en qué se está trabajando.

1. Haz fork del repositorio
2. Crea una rama con tu funcionalidad
3. Ejecuta los tests: `pytest`
4. Envía un PR

## 📄 Licencia

MIT — ver [LICENSE](LICENSE).

---

*Creado por [George Enrique V.](https://github.com/georgeenriquev) — parte del ecosistema [Zian-Tech](https://github.com/georgeenriquev).*
