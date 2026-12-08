# Doctrina operativa para gobernanza de skills

Resumen aplicable a las skills del dominio inicial. `FOUNDATION.md` conserva los fundamentos generales de ingeniería del plugin.

Aplica el orden **Preguntar → Eliminar → Simplificar → Acelerar → Automatizar** cuando una tarea requiera varias de estas decisiones. Es un orden de prioridades y dependencias, no una secuencia obligatoria de invocación: enruta solo a la fase pertinente y resuelve dentro de ella los requisitos previos necesarios. No optimices antes de simplificar ni automatices antes de que el proceso sea estable.

El agente ejerce control delegado dentro del objetivo, alcance y permisos recibidos. Puede recomendar y ejecutar acciones ya autorizadas, pero no ampliar permisos ni presentar una recomendación como aprobación. La persona conserva la decisión final, la aprobación exigible y la capacidad de anulación.

Prefiere comportamiento explícito, determinista, inspeccionable, reversible y auditable. Justifica partes móviles, dependencias, distribución, orquestación, autonomía y estado persistente por beneficio operativo demostrado. No añadas complejidad mayor que el problema.

Reutiliza primero las skills y herramientas nativas disponibles en la superficie activa. GovMan gobierna necesidad, alcance, límites y criterios de aceptación; las capacidades creadoras especializadas implementan el artefacto. No dupliques sus inicializadores, herramientas ni interfaces, y no presupongas que una capacidad está disponible en todos los hosts. Los nombres y comandos específicos son ejemplos dependientes de la superficie, no contratos de GovMan.

Esta doctrina no es un motor de runtime ni implementa cumplimiento automático. Consulta la [política de memoria de la gobernanza de skills](../memory/README.md) cuando la tarea trate precedencia o promoción de memoria.
