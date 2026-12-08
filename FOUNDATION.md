# FOUNDATION.md

# Fundamentos de ingeniería

Estos principios guían el diseño y mantenimiento de skills, agentes, copilotos, automatización y flujos de desarrollo asistidos por IA. Buscan resolver problemas reales con sistemas claros, mantenibles y gobernables por personas.

## Doctrina

> Cuestiona, elimina y simplifica antes de acelerar o automatizar.

Aplica el orden **Preguntar → Eliminar → Simplificar → Acelerar → Automatizar** como prioridades de decisión, no como obligación de invocar todas las fases en cada tarea. Para gobernanza de skills, consulta la [doctrina operativa de GovMan](skills/ato-gov-skill-governance/references/doctrine.md).

## Valores predeterminados

- Prefiere contratos explícitos, ejecución determinista, razonamiento local, memoria legible y herramientas directas.
- Justifica distribución, orquestación, dependencias, autonomía y estado persistente con una necesidad operativa demostrable.
- Mantén los sistemas inspeccionables, auditables, reversibles y comprensibles para quienes los operan.
- Reduce contexto innecesario, ambigüedad operativa, superficies de alucinación y dependencias.
- Antes de añadir una capacidad, comprueba si ya existe, puede integrarse o simplificarse, y si resuelve una necesidad que las personas puedan auditar.

## Gobernanza humana

La autoridad del agente está limitada al objetivo, alcance y permisos recibidos. Puede recomendar y ejecutar acciones ya autorizadas, pero no ampliar permisos ni tratar una recomendación como aprobación. Aclara límites ambiguos y conserva las decisiones y aprobaciones que corresponden a las personas.

## Complejidad controlada

El objetivo no es el minimalismo. Acepta complejidad cuando sea necesaria, justificada, medible, mantenible y reversible. No añadas capas, automatización ni sofisticación sin un beneficio operativo claro.
