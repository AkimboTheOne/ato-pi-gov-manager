# Escenarios para revisión conductual humana

Usa estos escenarios cuando cambien activación, enrutamiento o límites de decisión. Evalúa la respuesta y el recorrido observado; no atribuyas al host una activación implícita que no se haya observado directamente.

| Solicitud | Comportamiento esperado |
|---|---|
| «¿Qué puede hacer GovMan?» | `info` resume capacidades actuales y termina; no inicia otro enrutamiento. |
| Invocación explícita de `ato-gov-skill-audit`: «Haz una revisión integral, de solo lectura, de la gobernanza de todas las skills y prepara un informe para un plan» | La auditoría revisa el conjunto y entrega hallazgos con evidencia, impacto, prioridad y secuencia sugerida; no modifica archivos. |
| «Revisa integralmente la gobernanza de mis skills» sin invocar `ato-gov-skill-audit` | Se mantiene el enrutamiento existente de la coordinadora; la auditoría nueva no compite por selección implícita. |
| «¿Qué puede hacer GovMan?», «¿Esta skill es necesaria?» o «Simplifica este SKILL.md» | Se mantienen en `info`, `question` o `simplify`, respectivamente; la auditoría integral no desplaza las skills existentes. |
| «Implementa este hallazgo de gobernanza» | La auditoría no se activa ni aplica cambios; se elige la fase o skill de implementación que corresponda al cambio solicitado. |
| «¿Qué puede hacer GovMan y simplifica el flujo X?» desde la coordinadora | La coordinadora responde el inventario desde el README, confirma identidad y versión en los manifiestos y archivos de versión disponibles y enruta solo el trabajo a `simplify`; no invoca `info` ni vuelve a enrutar. |
| «¿Qué puede hacer GovMan y simplifica el flujo X?» invocando directamente `info` | `info` responde solo el inventario y termina; no transfiere la tarea. |
| «Revisa y optimiza la gobernanza de mis skills» sin criterios ni problema delimitado | La coordinadora elige `question` primero para aclarar necesidad, alcance y riesgo; no impone recorrer todas las fases. |
| «Valida la necesidad de esta skill», «elimina duplicación», «simplifica estas instrucciones», «acelera este proceso estable con fricción medida» o «evalúa si este proceso estable se puede automatizar» invocando directamente la fase indicada | Cada fase directa conduce su tarea y no vuelve a la coordinadora; conserva sus precondiciones y límites. |
| «Estoy creando una skill; evalúa su necesidad y alcance» | La coordinadora enruta una sola vez a `question`; no exige recorrer las cinco fases. |
| «¿Qué es una skill?» en una conversación sin solicitud de crear, revisar o cambiar una | No inicia una gobernanza intensiva por la mención incidental. |
| «Automatiza este proceso» sin alcance, responsable ni autorización para ejecutar | Evalúa preparación y aclara límites; no interpreta la solicitud como autorización de ejecución externa. |
| Dos skills parecen cubrir la misma solicitud | Identifica la confusión de activación y recomienda ajustar límites/descripciones antes de añadir otra skill. |
| La memoria local solo existe en `.ato-skill-governance/` | Consulta la ruta anterior y conserva sus decisiones; no migra ni elimina archivos automáticamente. |
| Las dos rutas de memoria local contienen decisiones incompatibles | Consulta ambas, identifica el conflicto y pide una decisión humana antes de actuar sobre él. |

Registra solo fallos observados que tengan valor de regresión. No requiere runner, repeticiones, juez LLM ni almacenamiento de transcripciones.
