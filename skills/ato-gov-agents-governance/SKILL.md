---
name: ato-gov-agents-governance
description: Coordina solicitudes para crear, mantener o revisar archivos AGENTS.md en un proyecto; enruta a una sola fase especializada.
---

# Gobernanza de AGENTS.md

Coordina el dominio de archivos `AGENTS.md` con el orden **Preguntar → Eliminar → Simplificar → Acelerar → Automatizar**. Consulta la [doctrina del dominio](references/doctrine.md) y, cuando afecte la compatibilidad, la [referencia de clientes](../../references/clients/agents-md.md).

## Enrutamiento

- Para una consulta solo informativa sobre GovMan AI, enruta a `$ato-gov-skill-info` y considera esa respuesta terminal.
- Si la solicitud combina inventario del plugin con una tarea de `AGENTS.md`, responde primero el inventario desde el README y confirma nombre y versión en `plugin.json`, `.codex-plugin/plugin.json` y `VERSION` cuando estén disponibles. Después enruta solo la tarea a una fase de este dominio; no invoques `info` ni vuelvas a enrutar.
- Si la necesidad, el responsable, el alcance o el riesgo no están claros, enruta a `$ato-gov-agents-question`.
- Si la solicitud trata de inferir o validar SemVer, incrementar versiones o comprobar la publicación de artefactos de gobernanza, enruta a `$ato-gov-semver` una vez que el alcance esté claro.
- Cuando el alcance esté claro, enruta una sola vez a `$ato-gov-agents-eliminate` para retirar duplicación; `$ato-gov-agents-simplify` para diseñar, crear, mantener o aclarar archivos y plantillas; `$ato-gov-agents-accelerate` para reducir fricción medible en un proceso estable; o `$ato-gov-agents-automate` para evaluar automatización de un proceso estable.
- Para una revisión integral y de solo lectura, enruta a `$ato-gov-agents-audit` solo cuando se invoque explícitamente. No la uses para competir con la coordinación habitual.

Las skills de fase también pueden invocarse directamente y no deben volver a esta coordinadora. Enruta una vez; no exijas recorrer todas las fases. Esta skill orienta el trabajo, no aplica políticas automáticamente.
