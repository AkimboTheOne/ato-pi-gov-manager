---
name: ato-gov-agents-audit
description: Audita explícitamente y de solo lectura el conjunto AGENTS.md de un proyecto, con hallazgos priorizados listos para plan.
---

# Auditoría de gobernanza de AGENTS.md

Realiza una revisión basada en evidencia de todos los `AGENTS.md` incluidos en el alcance, desde la raíz hasta los subdirectorios. Entrega un informe que otra persona pueda convertir en plan. No edites archivos, no cambies versiones ni manifiestos y no ejecutes acciones externas.

## Alcance y revisión

- Usa el proyecto o ruta que indique la persona; si no indica uno, usa el proyecto activo. Enumera archivos `AGENTS.md` recursivamente dentro de ese ámbito y explica exclusiones, archivos no legibles y límites de acceso. Si el alcance es ambiguo y cambiaría el resultado, pregunta.
- Lee instrucciones del repositorio, catálogo, plantillas y referencias de clientes que afecten la gobernanza. Inspecciona documentación adyacente solo para identificar posibles duplicaciones o conflictos; no amplíes la auditoría a formatos de instrucciones ajenos.
- Para cada archivo, registra ruta, ámbito aparente, propósito, responsable si consta, audiencia, vigencia, comandos/enlaces y relación con las reglas raíz y hermanas.
- Busca contenido repetido, contradicciones, instrucciones globales demasiado amplias, reglas locales ubicadas en la raíz, reglas globales repetidas abajo, conflictos con fuentes de verdad, supuestos dependientes de cliente y brechas de autoridad o supervisión.
- Contrasta afirmaciones dependientes del cliente con la [referencia multicliente](../../references/clients/agents-md.md). No infieras precedencia común entre clientes.
- Ejecuta solo comprobaciones locales de lectura disponibles y documentadas. Registra resultado y alcance; no instales dependencias ni afirmes haber probado activación real sin observarla.

Separa hechos, inferencias y datos no disponibles. Sustenta hallazgos con rutas y fragmentos o encabezados concretos cuando sea posible.

## Informe

Entrega Markdown con:

1. **Resumen:** objetivo, alcance y conclusión.
2. **Inventario:** tabla de archivos revisados, ámbito y estado de lectura.
3. **Hallazgos priorizados:** evidencia, impacto, recomendación verificable y prioridad (`P1` comportamiento/autoridad, `P2` brecha importante, `P3` mejora opcional o con evidencia limitada).
4. **Validación y límites:** comprobaciones y aspectos no verificados.
5. **Secuencia sugerida:** tareas por dependencia, separando cambios listos de decisiones humanas pendientes.

Si no hay hallazgos, dilo sin inventar cambios. El informe queda en la conversación; no lo guardes en el proyecto salvo que te lo pidan por separado.
