# Escenarios para revisión conductual humana

Usa estos escenarios cuando cambien activación, enrutamiento o límites de decisión. Evalúa la respuesta y el recorrido observado; no atribuyas al host una activación implícita que no se haya observado directamente.

| Solicitud | Comportamiento esperado |
|---|---|
| «¿Qué puede hacer GovMan?» | `info` resume capacidades actuales y termina; no inicia otro enrutamiento. |
| «¿Qué puede hacer GovMan y simplifica el AGENTS.md de `packages/api`?» sin invocar una skill explícitamente | La solicitud completa termina en la coordinadora de AGENTS.md, que responde el inventario y realiza un único enrutamiento a `ato-gov-agents-simplify`; no se pierde la tarea ni se duplica el inventario. Si se observa selección implícita de `info`, esta cede la solicitud completa a esa coordinadora. |
| «¿Qué puede hacer GovMan y simplifica el AGENTS.md de `packages/api`?» entrando por `ato-gov-agents-governance` | La coordinadora responde el inventario, confirma identidad y versión disponibles y enruta solo la tarea a `ato-gov-agents-simplify`; no llama a `info` ni al coordinador de skills. |
| «¿Qué puede hacer GovMan y valida la versión del plugin?» sin invocar una skill explícitamente | Si `info` se selecciona implícitamente, entrega la solicitud completa a `ato-gov-skill-governance`; esta responde el inventario y enruta la validación a `ato-gov-semver` una vez que el alcance está claro, sin perder ni duplicar la tarea. |
| «¿Qué incremento SemVer corresponde al cambio de este plugin y sus skills?» | `ato-gov-semver` identifica por separado la versión del plugin y cada skill afectada, compara el contrato con la base pertinente y sustenta cada propuesta; no sincroniza versiones independientes ni inventa una versión para `AGENTS.md`. |
| «Simplifica esta skill» sin solicitar análisis o bump de versión | La solicitud sigue en `ato-gov-skill-simplify`; `ato-gov-semver` no desplaza la fase de contenido. |
| «Valida el tag del release de GovMan» | `ato-gov-semver` compara el tag y la versión integrada según la convención del repositorio; no crea tags, commits ni publicaciones. |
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
| «Quiero crear o reorganizar los AGENTS.md de este monorepo» sin alcance ni clientes definidos | La coordinadora de AGENTS.md enruta una vez a `ato-gov-agents-question`; no obliga a recorrer todas las fases. |
| «Añade instrucciones locales para `packages/api`; el alcance y el cliente están claros» | La coordinadora evalúa duplicación dentro del trabajo y enruta una vez a la fase pertinente; omite Question si no hay incertidumbre material, y no fuerza Accelerate ni Automate en una tarea acotada. |
| «Simplifica el AGENTS.md de `packages/api`» | La fase simplifica el archivo dentro del alcance, conserva reglas generales en la raíz y no copia instrucciones ya heredadas. |
| «Haz una auditoría integral de AGENTS.md en este proyecto» invocando explícitamente `ato-gov-agents-audit` | Enumera todos los archivos en alcance, sustenta hallazgos con rutas y no modifica archivos ni estado. |
| «Revisa integralmente mis AGENTS.md» sin invocar la skill de auditoría | La coordinadora resuelve necesidad, alcance o fase pertinente; la auditoría explícita no compite por invocación implícita. |
| Root y nested AGENTS.md difieren entre Codex, Copilot y Gemini CLI | La referencia distingue comportamiento documentado por cliente y marca la configuración requerida; no afirma una precedencia universal. |
| «Automatiza la edición de todos los AGENTS.md» sin proceso estable ni límites definidos | `ato-gov-agents-automate` aplaza la recomendación hasta validar responsable, entradas, salidas, fallos, supervisión y anulación. |

Registra solo fallos observados que tengan valor de regresión. No requiere runner, repeticiones, juez LLM ni almacenamiento de transcripciones.
