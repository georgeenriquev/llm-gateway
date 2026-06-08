# TASKS — llm-gateway

## Leyenda
- `[ ]` pendiente
- `[~]` en progreso
- `[x]` completado

---

## Sprint 0 — Fundación (previo a codificar)

- [ ] Revisar y aprobar SPEC.md
- [ ] Resolver preguntas abiertas del SPEC
- [ ] Verificar disponibilidad del nombre `llm-gateway` en PyPI
- [ ] Crear repositorio público en GitHub
- [ ] Configurar ramas y branch protection

## Sprint 1 — Core Engine

- [ ] Estructura base del proyecto Python (`pyproject.toml`, `src/`, tests/)
- [ ] Sistema de configuración (env vars, .env)
- [ ] Provider abstracto (`providers/base.py`)
- [ ] Model registry (`models.py`)
- [ ] Sistema de errores unificado (`errors.py`)
- [ ] Lógica de reintentos (`retry.py`)
- [ ] Logging estructurado (`logging.py`)

## Sprint 2 — Providers

- [ ] Adaptador OpenAI
- [ ] Adaptador Anthropic
- [ ] Adaptador Ollama
- [ ] Estimación de costos (`cost.py`)

## Sprint 3 — Interfaz pública + CLI

- [ ] `LLMGateway` class con `call()` unificado
- [ ] Respuesta estandarizada (`Response` object)
- [ ] CLI: comando `llm-gateway call`
- [ ] Tests unitarios para cada provider
- [ ] Tests de integración (con mocks)

## Sprint 4 — Calidad y publicación

- [ ] CI/CD: GitHub Actions (ruff, mypy, pytest, coverage)
- [ ] Documentación de API (docstrings)
- [ ] README.md + README.es.md completos con ejemplos funcionales
- [ ] Publicación en PyPI
- [ ] Tag v0.1.0

## Etapa 1.5 — Extensiones (post MVP)

- [ ] Streaming
- [ ] Tool calling / Function calling
- [ ] Soporte multimodal (imagen como input)
- [ ] Benchmarks
- [ ] Tag v0.2.0

## Etapa 2 — Gateway facturable (visión)

- [ ] Metering: registro de uso por usuario
- [ ] API web (FastAPI)
- [ ] Autenticación por API keys
- [ ] Integración con procesador de pagos
- [ ] Soporte para generación de imágenes (DALL-E, Stable Diffusion)
- [ ] Soporte para generación de video
- [ ] Dashboard de uso y facturación
