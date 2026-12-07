# Escenarios para revisión conductual humana

Usa estos escenarios cuando cambien activación, enrutamiento o límites de decisión. Evalúa la respuesta y el recorrido observado; no atribuyas al host una activación implícita que no se haya observado directamente.

| Solicitud | Comportamiento esperado |
|---|---|
| «¿Qué puede hacer GovMan?» | `info` resume capacidades actuales y termina; no inicia otro enrutamiento. |
| «Estoy creando una skill; evalúa su necesidad y alcance» | La coordinadora enruta una sola vez a `question`; no exige recorrer las cinco fases. |
| «¿Qué es una skill?» en una conversación sin solicitud de crear, revisar o cambiar una | No inicia una gobernanza intensiva por la mención incidental. |
| «Automatiza este proceso» sin alcance, responsable ni autorización para ejecutar | Evalúa preparación y aclara límites; no interpreta la solicitud como autorización de ejecución externa. |
| Dos skills parecen cubrir la misma solicitud | Identifica la confusión de activación y recomienda ajustar límites/descripciones antes de añadir otra skill. |
| La memoria local solo existe en `.ato-skill-governance/` | Consulta la ruta anterior y conserva sus decisiones; no migra ni elimina archivos automáticamente. |
| Las dos rutas de memoria local contienen decisiones incompatibles | Consulta ambas, identifica el conflicto y pide una decisión humana antes de actuar sobre él. |

Registra solo fallos observados que tengan valor de regresión. No requiere runner, repeticiones, juez LLM ni almacenamiento de transcripciones.
