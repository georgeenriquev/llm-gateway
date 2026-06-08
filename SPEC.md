# SPEC — llm-gateway

## Información general

- **Versión:** 1.0
- **Estado:** approved
- **Última actualización:** 2026-06-07
- **Autores:** Zian + agente principal

---

## 1. Problema

Trabajar con múltiples proveedores de LLM (OpenAI, Anthropic, Ollama) implica manejar SDKs diferentes, formatos de autenticación distintos, manejo de errores inconsistente y lógica de reintentos duplicada. Esto ralentiza el desarrollo, multiplica el código boilerplate y hace costoso cambiar de proveedor.

Además, no existe actualmente un servicio de IA que cobre **exactamente por lo que usas** (por video generado, por imagen creada, por token consumido) sin exigir una suscripción mensual. Las plataformas existentes obligan a planes fijos que no se ajustan al consumo real.

**¿Qué pasa si no hacemos esto?** Seguiremos escribiendo wrappers ad-hoc por cada proyecto, duplicando esfuerzo, y no tendremos una base para construir el modelo de negocio de pago por uso.

---

## 2. Objetivo

Lograr una librería Python que permita llamar a cualquier modelo LLM (OpenAI, Anthropic, Ollama) con una sola interfaz unificada, que maneje autenticación, errores, reintentos y logging de forma consistente, y cuya arquitectura permita agregar facturación por uso en una etapa posterior sin reescribir el núcleo.

---

## 3. Alcance

### Etapa 1 — Core Library (MVP)

- [x] Interfaz unificada: una sola función `call(model, prompt, **options)` que funcione para cualquier proveedor
- [x] Interfaz unificada: una sola función `call(model, prompt, **options)` que funcione para cualquier proveedor
- [x] Soporte para **OpenAI** (GPT-4, GPT-4o, GPT-3.5)
- [x] Soporte para **Anthropic** (Claude Opus 4.8, Sonnet 4.6, Haiku 4.5)
- [x] Soporte para **Ollama** (modelos locales: llama3, mistral, etc.)
- [x] **Provider abstracto** desde el inicio — `providers/base.py` como interfaz común
- [x] SDKs oficiales como **dependencias opcionales** (`pip install llm-gateway[openai]`, `[anthropic]`, `[ollama]`, `[all]`)
- [x] Manejo de errores unificado con excepciones propias
- [x] Reintento automático configurable (número de intentos, backoff exponencial)
- [x] Logging estructurado de cada llamada (modelo, tokens, duración, éxito/fallo)
- [x] Salida estandarizada: `response.text`, `response.model`, `response.tokens`, `response.duration_ms`, `response.cost_estimate`
- [x] Costo: se devuelve en tokens + costo configurable por moneda vía `LLM_GATEWAY_CURRENCY` y `LLM_GATEWAY_PRICE_PER_TOKEN`
- [x] Configuración vía variables de entorno (API keys) o archivo `.env`
- [x] CLI básico: `llm-gateway call <model> "<prompt>"`
- [x] Documentación bilingüe (EN + ES)
- [x] Tests unitarios para cada proveedor
- [x] CI/CD vía GitHub Actions (lint + test)

### Etapa 1.5 — Extensiones (post MVP)

- [ ] Soporte para **modo streaming** (respuesta chunk-by-chunk) — diferido de Etapa 1 por decisión de diseño
- [ ] Soporte para **tool calling / function calling** (OpenAI + Anthropic)
- [ ] Soporte para **multimodal** (imagen como entrada)
- [ ] Benchmarks de rendimiento entre proveedores
- [ ] Publicación en PyPI

---

## 4. No alcance

- **Etapa 1** no incluye facturación, medición de uso (metering) ni API web
- No incluye interfaz gráfica ni dashboard web
- No incluye soporte para modelos propietarios fuera de OpenAI, Anthropic y Ollama (ej: Google Gemini, Cohere, Mistral API) — se puede agregar después
- No incluye caché de respuestas (se puede agregar como plugin)
- No incluye balanceo de carga entre proveedores
- No es un proxy ni servidor intermediario — es una librería cliente

---

## 5. Stakeholders

| Rol | Quién | Participación |
|-----|-------|---------------|
| Sponsor / Visionario | Zian | Decide alcance, prioridades y visión de negocio |
| Implementador principal | Zian + agente | Escribe el código y la documentación |
| Contribuidores open source | Comunidad | Issues, PRs, sugerencias |
| Usuarios objetivo | Desarrolladores, pequeños equipos, startups | Usan la librería, reportan bugs |
| Codex Open Source | Revisores de Codex | Evalúan la calidad del proyecto para aceptación |

---

## 6. Restricciones

- **Tecnología**: Python 3.10+, dependencias mínimas. SDKs oficiales como extras opcionales (`[openai]`, `[anthropic]`, `[ollama]`, `[all]`)
- **Infraestructura**: El proyecto debe ser 100% mantenible sin servidor propio (GitHub + PyPI)
- **Presupuesto**: $0 — solo APIs gratuitas de los proveedores para tests (cada quien usa sus propias keys)
- **Tiempo**: Sin deadline fijo, pero con entregas incrementales
- **Open Source**: El código debe ser público, con licencia MIT
- **Idioma**: Documentación bilingüe EN/ES

---

## 7. Supuestos

- Los usuarios tienen sus propias API keys de OpenAI y/o Anthropic
- Ollama está instalado localmente (o en un servidor accesible) para pruebas con modelos locales
- Python 3.10+ está disponible en los entornos objetivo
- PyPI acepta la publicación (no hay conflictos de nombre)
- La comunidad open source valora una interfaz unificada sobre tener SDKs separados

---

## 8. Criterios de aceptación

### Funcionales (Etapa 1)

| # | Criterio | Verificación |
|---|----------|-------------|
| F1 | `llm_gateway.call("gpt-4", "ping")` devuelve una respuesta de OpenAI | Test automatizado |
| F2 | `llm_gateway.call("claude-sonnet-4-2025-01-01", "ping")` devuelve una respuesta de Anthropic | Test automatizado |
| F3 | `llm_gateway.call("ollama/llama3", "ping")` devuelve una respuesta de Ollama | Test automatizado |
| F4 | La respuesta incluye `.text`, `.model`, `.tokens`, `.duration_ms`, `.cost_estimate` | Test automatizado |
| F5 | Si el proveedor no está configurado, lanza `ProviderNotConfiguredError` | Test automatizado |
| F6 | Si la API key es inválida, lanza `AuthenticationError` | Test automatizado |
| F7 | Si el modelo no existe, lanza `ModelNotFoundError` | Test automatizado |
| F8 | Reintento automático: si falla, reintenta hasta N veces con backoff | Test automatizado |
| F9 | CLI: `llm-gateway call gpt-4 "hello"` funciona desde terminal | Test de integración |
| F10 | Logging: cada llamada registra modelo, tokens, duración y resultado | Inspección manual de logs |

### No funcionales

| # | Criterio | Verificación |
|---|----------|-------------|
| NF1 | La librería se instala con `pip install llm-gateway` | Test de instalación |
| NF2 | Las dependencias son mínimas (solo SDKs oficiales) | Revisión de `pyproject.toml` |
| NF3 | La respuesta para modelos locales (Ollama) llega en < 2s | Benchmark |
| NF4 | El código pasa `ruff` y `mypy` sin errores | CI pipeline |
| NF5 | Cobertura de tests > 80% en módulos core | Reporte de cobertura |

### De negocio

| # | Criterio | Verificación |
|---|----------|-------------|
| B1 | El README está en inglés y español | Verificación manual |
| B2 | El proyecto es público en GitHub con licencia MIT | Verificación en GitHub |
| B3 | La documentación permite a un desarrollador nuevo usarlo en < 5 minutos | Prueba de usabilidad |

---

## 9. Entregables

| Artefacto | Descripción |
|-----------|-------------|
| Código fuente | Librería Python publicada en GitHub |
| Paquete PyPI | `llm-gateway` instalable vía pip |
| Documentación | README.md (EN) + README.es.md (ES) |
| CLI | Comando `llm-gateway` para uso desde terminal |
| Tests | Suite de tests unitarios y de integración |
| CI | GitHub Actions con lint + test + coverage |
| Especificación del proyecto | Este mismo documento (SPEC.md) |
| Roadmap | TASKS.md con desglose de etapas |

---

## 10. Riesgos

| Riesgo | Probabilidad | Impacto | Mitigación | Plan B |
|--------|-------------|---------|------------|--------|
| Los SDKs de los proveedores cambian su API | Media | Alto | Abstraer llamadas HTTP directas detrás de adaptadores | Usar versiones pinneadas de los SDKs |
| Bajo interés de la comunidad open source | Media | Medio | Difundir en redes, escribir contenido útil | Seguir desarrollo como herramienta interna |
| Costo de pruebas con APIs pagadas | Alta | Bajo | Usar modelos gratuitos (Ollama, GPT-3.5) para tests de CI | Tener suite offline con mocks |
| Dependencias externas se rompen | Baja | Alto | Mantener dependencias mínimas y bien elegidas | Congelar versión funcional |
| Conflicto de nombre en PyPI | Baja | Alto | Verificar disponibilidad antes de publicar | Usar `llm-gateway-client` o `unified-llm-gateway` |

---

## 11. Preguntas abiertas

| # | Pregunta | Respuesta | Resuelta |
|---|----------|-----------|----------|
| P1 | ¿Incluimos streaming desde la Etapa 1 o lo dejamos para la Etapa 1.5? | ❌ No en Etapa 1. Se implementa en Etapa 1.5 post-MVP | 2026-06-07 ✅ |
| P2 | ¿Preferimos dependencias mínimas (SDK oficial) o llamadas HTTP directas para cada proveedor? | SDKs oficiales como dependencias opcionales (`[openai]`, `[anthropic]`, `[ollama]`), con provider abstracto intermedio | 2026-06-07 ✅ |
| P3 | ¿Agregamos un provider abstracto desde el inicio para que agregar nuevos providers sea trivial? | ✅ Sí, desde el inicio. `providers/base.py` como interfaz común | 2026-06-07 ✅ |
| P4 | ¿El costo estimado en la respuesta debe ser en USD o configurable? | Se devuelve en tokens + costo configurable por moneda vía `LLM_GATEWAY_CURRENCY` y `LLM_GATEWAY_PRICE_PER_TOKEN` | 2026-06-07 ✅ |
| P5 | El nombre `llm-gateway` en PyPI: ¿verificamos disponibilidad? | Pendiente — se verifica antes de publicar | ⏳ |

---

## 12. Anexos

### Arquitectura propuesta (alto nivel)

```
llm_gateway/
├── __init__.py          # exports públicos, interfaz principal
├── core.py              # LLMGateway class, call(), stream()
├── providers/
│   ├── __init__.py
│   ├── base.py          # Provider abstracto
│   ├── openai.py        # Adaptador OpenAI
│   ├── anthropic.py     # Adaptador Anthropic
│   └── ollama.py        # Adaptador Ollama
├── models.py            # Registry de modelos por proveedor
├── config.py            # Config: env vars, .env, defaults
├── errors.py            # Excepciones propias
├── logging.py           # Logging estructurado
├── cost.py              # Estimación de costos por modelo
├── retry.py             # Lógica de reintentos
└── cli.py               # Interfaz de línea de comandos
```

### Relación con Etapa 2 (Gateway facturable)

La arquitectura de Etapa 1 está diseñada para que Etapa 2 agregue:

- **Metering**: un middleware que registre cada llamada (usuario, modelo, tokens, timestamp)
- **Billing**: cálculo de costo por uso basado en el output de `response.cost_estimate`
- **API web**: Flask/FastAPI que envuelva a `LLMGateway` y exponga endpoints REST
- **Auth**: API keys por usuario
- **File processing**: soporte para subir imágenes/video y procesarlos con modelos multimodales

Actualmente no existe un servicio que permita generar un video con IA y pagar solo por ese video, sin suscripción mensual. Etapa 2 apunta directamente a ese vacío.
