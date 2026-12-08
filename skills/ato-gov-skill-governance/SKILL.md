---
name: ato-gov-skill-governance
description: Coordina solicitudes para crear, revisar o evolucionar skills. Úsala como entrada automática cuando haya que determinar el alcance o la fase pertinente; deriva el trabajo a una sola skill especializada.
---

# GovMan Skill Governance

GovMan AI gobierna artefactos de inteligencia artificial; esta skill coordina su dominio actual de skills con el orden **Preguntar → Eliminar → Simplificar → Acelerar → Automatizar**. Consulta [la doctrina compartida](references/doctrine.md).

Para decisiones de precedencia o promoción de memoria, consulta la [política de memoria](memory/README.md). El charter de esta skill está en [charter.md](charter.md).

## Enrutamiento

- Para una consulta solo informativa sobre GovMan AI, enruta a `$ato-gov-skill-info` y considera esa respuesta terminal.
- Si la solicitud combina el inventario del plugin con una tarea, responde el inventario desde el catálogo del README y confirma nombre y versión en `plugin.json`, `.codex-plugin/plugin.json` y `VERSION` cuando estén disponibles. Después enruta solo la tarea a una fase; no invoques `info` ni vuelvas a enrutar.
- Si necesidad, alcance o riesgo siguen sin aclararse, elige `$ato-gov-skill-question`. Cuando la tarea ya esté delimitada, enruta a una sola skill: `$ato-gov-skill-eliminate` para retirar complejidad; `$ato-gov-skill-simplify` para aclarar estructura, instrucciones, plantillas o metadatos; `$ato-gov-skill-accelerate` para optimizar un proceso estable con fricción medible; `$ato-gov-skill-automate` para evaluar la preparación de un proceso estable para automatización.
- Para inferir o validar SemVer, coordinar incrementos de versión o comprobar versiones de skills y del plugin, enruta a `$ato-gov-semver` cuando el alcance y el impacto estén claros.

Enruta una vez y deja que la skill seleccionada conduzca el trabajo. Si varias fases parecen aplicables, usa el orden de prioridades para elegir la primera decisión pendiente; no exijas recorrer las cinco fases. Las skills de fase y `info` no enrutan de vuelta aquí. `info` termina tras una consulta de inventario, incluso si se invoca directamente con una tarea adicional. Si una skill de fase se invoca directamente, omite esta coordinación. Esta skill orienta decisiones; no implementa políticas en runtime.
