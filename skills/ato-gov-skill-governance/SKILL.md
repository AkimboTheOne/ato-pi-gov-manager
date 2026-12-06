---
name: ato-gov-skill-governance
description: Coordina solicitudes para crear, revisar o evolucionar skills. Úsala como entrada automática cuando haya que determinar el alcance o la fase pertinente; deriva el trabajo a una sola skill especializada.
---

# GovMan Skill Governance

GovMan AI gobierna artefactos de inteligencia artificial; esta skill coordina su dominio actual de skills con el orden **Preguntar → Eliminar → Simplificar → Acelerar → Automatizar**. Consulta [la doctrina compartida](references/doctrine.md).

Para decisiones de precedencia o promoción de memoria, consulta la [política de memoria](memory/README.md). El charter de esta skill está en [charter.md](charter.md).

## Enrutamiento

- Si preguntan qué puede hacer GovMan AI, enruta a `$ato-gov-skill-info` y considera esa respuesta terminal. Si también solicitan trabajo, conserva el inventario ya obtenido y enruta únicamente la tarea a una fase; no vuelvas a `info`.
- En una tarea de gobernanza, determina la etapa pertinente y enruta a una sola skill: `$ato-gov-skill-question` para validar necesidad, alcance o riesgo; `$ato-gov-skill-eliminate` para retirar complejidad; `$ato-gov-skill-simplify` para aclarar estructura, instrucciones, plantillas o metadatos de skills; `$ato-gov-skill-accelerate` para optimizar un proceso estable; `$ato-gov-skill-automate` para evaluar automatización.

Enruta una vez y deja que la skill seleccionada conduzca el trabajo. No exijas pasar por las cinco fases cuando la tarea solo necesite una. Las skills de fase y `info` no enrutan de vuelta aquí. Si una skill especializada se invoca directamente, omite esta coordinación. Esta skill orienta decisiones; no implementa políticas en runtime.
