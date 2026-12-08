# Ubicación de las primitivas operativas

## Aprendizaje

El `SKILL.md` debe conservar las primitivas esenciales que orientan el comportamiento y permiten usar la skill sin cargar todas sus referencias. Los procedimientos y detalles extensos pueden distribuirse en referencias enfocadas cuando mejoren la claridad y la carga progresiva; cada referencia debe estar enlazada desde el punto de entrada y leerse solo cuando sea pertinente.

Esta distribución mantiene la doctrina y el comportamiento alineados sin convertir las referencias en autoridades independientes: `SKILL.md` conserva el flujo esencial, los límites compartidos y las condiciones de navegación; las referencias desarrollan instrucciones específicas sin duplicarlas. En la skill coordinadora, el punto de entrada conserva el orden de las cinco fases y enruta solo a la pertinente; no impone recorrerlas todas para cada solicitud.

## Evidencia

Este aprendizaje se precisó al reorganizar `ato-skill-governance`: el punto de entrada debe conservar las cinco primitivas del circuito, mientras los detalles de cada una se cargan desde referencias por categoría cuando la tarea lo requiere.

## Notas de gobernanza

- Compatible con el orden de prioridades y dependencias: Preguntar (Question), Eliminar (Eliminate), Simplificar (Simplify), Acelerar (Accelerate) y Automatizar (Automate), sin requerir todas las fases en cada solicitud.
- Reduce duplicación sin añadir comportamiento en runtime, estado oculto ni orquestación.
- Divide instrucciones solo cuando haya una necesidad concreta; evita referencias vacías, duplicación y capas de navegación innecesarias.
