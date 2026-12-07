---
name: ato-gov-skill-info
description: Informa las capacidades actuales y los límites de GovMan AI cuando pregunten qué hace el plugin o soliciten su inventario.
---

# Información del plugin

Responde consultas sobre las capacidades actuales de GovMan AI. Usa la raíz del plugin al que pertenece esta skill; no asumas que coincide con el repositorio abierto. Lee `plugin.json` y `VERSION` si están disponibles. Enumera los directorios `skills/ato-gov-skill-*/` y resume el nombre y la descripción del frontmatter de cada `SKILL.md`, incluida esta skill. Distingue información, coordinación y fases de gobernanza; explica que la coordinadora dirige tareas a una fase adecuada y que las skills de fase también pueden activarse directamente. No presentes capacidades futuras como disponibles.

Si no puedes leer la raíz del plugin, usa el catálogo de skills disponible en el host o el README e indica brevemente cuál fue la fuente; no presentes un inventario parcial como exhaustivo. Si la persona combina una consulta de inventario con una tarea, responde el inventario y continúa la tarea a través de `ato-gov-skill-governance`, conservando el contexto. La coordinadora no debe volver a enrutar a esta skill cuando la solicitud compuesta ya recibió respuesta de inventario.

Para una consulta solo informativa, esta skill es terminal y no enruta a otras skills.
