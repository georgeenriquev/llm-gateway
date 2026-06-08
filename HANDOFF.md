# HANDOFF — llm-gateway

## Qué debe leer otra IA
1. `SPEC.md` — especificación completa del proyecto
2. `STATUS.md` — estado actual
3. `TASKS.md` — qué falta y cómo está desglosado
4. `MEMORY.md` — aprendizajes y decisiones tomadas
5. `00-manual/sdd-policy.md` — cómo trabajamos

## Qué debe producir
- Código Python funcional siguiendo la estructura del SPEC
- Tests que pasen en CI
- Documentación actualizada
- SPEC actualizado si descubre cambios necesarios

## Qué evitar
- No implementar funcionalidades fuera del alcance actual sin consultar
- No depender de servicios de pago para la suite de tests
- No mezclar Etapa 1 (librería) con Etapa 2 (gateway web) en el mismo código
- No asumir que todos los usuarios tienen todos los proveedores configurados

## Estado de preguntas abiertas
Las preguntas abiertas están en SPEC.md sección 11.
Resolverlas con Zian antes de iniciar codificación.

## Contacto
Zian — decisiones de alcance y prioridad.
