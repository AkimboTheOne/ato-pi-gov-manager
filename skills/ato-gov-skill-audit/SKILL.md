---
name: ato-gov-skill-audit
description: Audita de solo lectura la gobernanza del conjunto de skills de un proyecto y entrega un informe priorizado listo para convertir en plan. Invócala explícitamente para una revisión integral; no la uses para inventarios, cambios de una skill, revisión de código o implementación de hallazgos.
---

# Auditoría de gobernanza de skills

Produce una revisión basada en evidencia del objetivo y de las skills comprendidas en el alcance. El resultado es un informe que otra persona puede convertir en plan; no edites archivos ni implementes recomendaciones.

## Alcance y límites

- Usa el repositorio o la ruta que indique la persona. Si no indica uno, usa el proyecto activo. Si el objetivo o el conjunto de skills no se puede determinar y la ambigüedad cambiaría el resultado, pregunta antes de cerrar la revisión.
- Revisa todas las skills del conjunto solicitado y solo los documentos compartidos que afecten su gobernanza: instrucciones locales, catálogo, manifiestos, metadatos, referencias, políticas, plantillas, memoria y escenarios existentes.
- No sustituyas `ato-gov-skill-question` para evaluar la necesidad de una skill individual, `ato-gov-skill-simplify` para aclarar instrucciones puntuales, `ato-gov-skill-eliminate` para retirar complejidad ni `ato-gov-skill-info` para consultas de inventario.
- No cambies archivos, versiones, manifiestos, memoria ni estado externo. Una recomendación no es aprobación para implementar.

## Revisión

1. Lee las instrucciones aplicables y define el objetivo, alcance incluido y excluido. Enumera las skills desde el origen del proyecto; no infieras un catálogo completo a partir de un inventario parcial.
2. Para cada skill, contrasta propósito y activador, responsabilidad, límites, salida esperada, invocación directa o implícita, referencias y metadatos.
3. Busca confusión de activación, rutas duplicadas o circulares, contradicciones entre skills y políticas, repetición documental, referencias o plantillas sin uso, y brechas en la supervisión humana, memoria o límites de runtime.
4. Comprueba coherencia del inventario, manifiestos, versiones y enlaces. Ejecuta solo validaciones locales ya disponibles y documentadas que sean de lectura; registra su resultado y alcance. No instales dependencias, crees validadores ni afirmes haber probado la activación real de un host sin observarla.
5. Aplica **Preguntar → Eliminar → Simplificar → Acelerar → Automatizar** como orden de análisis cuando sea pertinente; no fuerces todas las fases ni recomiendes aceleración o automatización sin evidencia de estabilidad y necesidad.

Separa hechos observados, inferencias y datos no disponibles. Sustenta hallazgos con rutas y líneas cuando sea posible. Si una contradicción afecta seguridad, autorización o comportamiento, explica su consecuencia concreta. Si no hay hallazgos, dilo sin inventar cambios.

## Informe listo para plan

Entrega el informe en Markdown con estas secciones:

1. **Resumen:** objetivo revisado, alcance y conclusión general.
2. **Hallazgos priorizados:** tabla con artefacto o skill, evidencia, impacto, recomendación concreta, categoría y prioridad.
3. **Validación y límites:** comprobaciones ejecutadas, resultado y aspectos que no se pudieron verificar.
4. **Secuencia sugerida:** tareas ordenadas por dependencia, con criterios de aceptación breves; separa los cambios inmediatos de lo que requiere datos o decisión humana.

Usa las categorías **Conservar, Eliminar, Simplificar, Acelerar, Automatizar** o **Aplazar**. Prioriza como **P1** los defectos de enrutamiento, autoridad o comportamiento; **P2** las ambigüedades o brechas de revisión importantes; y **P3** las mejoras opcionales o sin evidencia suficiente. Mantén la tabla breve y cada recomendación verificable. El informe queda en la conversación y puede copiarse a un plan; no lo guardes en el repositorio salvo que te lo pidan.
