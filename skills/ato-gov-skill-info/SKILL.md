---
name: ato-gov-skill-info
description: Informa las capacidades actuales y los límites de GovMan AI para consultas de inventario; delega las solicitudes mixtas a la coordinadora del dominio solicitado.
---

# Información del plugin

Responde consultas sobre las capacidades actuales de GovMan AI. Usa la raíz del plugin al que pertenece esta skill; no asumas que coincide con el repositorio abierto. Lee `plugin.json` y `VERSION` si están disponibles. Enumera los directorios `skills/ato-gov-skill-*/`, `skills/ato-gov-agents-*/` y `skills/ato-gov-semver/`, y resume el nombre y la descripción del frontmatter de cada `SKILL.md`, incluida esta skill. Distingue información, coordinación y fases de gobernanza; explica que cada coordinadora dirige tareas a una fase adecuada y que las skills de fase también pueden activarse directamente. No presentes capacidades futuras como disponibles.

Si no puedes leer la raíz del plugin, usa el catálogo de skills disponible en el host o el README e indica brevemente cuál fue la fuente; no presentes un inventario parcial como exhaustivo. Si la persona combina inventario con una tarea y esta skill fue invocada directamente, responde solo el inventario y termina. Si `info` se seleccionó implícitamente para esa solicitud mixta, no respondas ni el inventario ni la tarea aquí: pasa la solicitud completa a `ato-gov-skill-governance` si la tarea trata de skills o de versionado SemVer; a `ato-gov-agents-governance` si trata de archivos `AGENTS.md`. La coordinadora elegida responde el inventario y continúa con la tarea sin volver a invocar `info`; para SemVer, la coordinadora de skills enruta a `ato-gov-semver`.

Esta skill es terminal para consultas solo de inventario y cuando se invoca directamente con una tarea adicional. Para solicitudes mixtas seleccionadas implícitamente, delega la solicitud completa a una sola coordinadora de dominio.
