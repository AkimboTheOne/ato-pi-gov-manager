---
name: ato-gov-semver
description: Infiere y valida versiones SemVer de GovMan y de artefactos de gobernanza; úsala al preparar un PR, validar un cambio o revisar una publicación.
---

# Gobernanza SemVer

Determina el incremento de versión de acuerdo con el impacto observable en el contrato de cada artefacto de gobernanza. Consulta la [política local de GovMan](references/govman-policy.md) para los archivos y convenciones de este plugin; al trabajar en otro proyecto, usa la política de ese proyecto.

## Aplicación

- Identifica el alcance (diff del PR, cambios desde el último release o rutas indicadas) y determina si el proyecto adopta SemVer. Inspecciona las instrucciones, manifiestos, documentación, scripts y tags pertinentes. No supongas un nombre de archivo, prefijo de tag o fuente de versión únicos.
- Separa los ámbitos de versión: plugin o paquete, cada skill y cualquier artefacto adicional que el proyecto versione. Una skill puede requerir su propio incremento además del incremento del plugin. No impongas SemVer a `AGENTS.md`, plantillas u otros artefactos si el proyecto no los versiona.
- Compara el cambio con el contrato visible del artefacto. Propón **MAJOR** para cambios incompatibles, **MINOR** para capacidad compatible nueva y **PATCH** para correcciones compatibles. Si un ámbito contiene varios impactos, elige el incremento mayor respaldado por evidencia. Para `0.y.z`, sigue la política local; no infieras estabilidad ni fuerces `1.0.0`.
- Valida SemVer 2.0.0, la precedencia de prerelease/build y la coherencia de cada fuente con sus representaciones sincronizadas y convención de tags. Si la política falta o las fuentes discrepan, explica la ambigüedad y pide una decisión antes de editar.

## Modo de trabajo

- En una invocación de análisis o validación, informa versión actual, propuesta, incremento, evidencia y dudas; no edites.
- Como parte explícita de preparar un PR, actualiza las fuentes de versión y sus representaciones requeridas por la política del proyecto, sin pedir aprobación adicional para ese bump. No cambies artefactos fuera del alcance del PR.
- Para una publicación, valida la versión integrada y el tag esperado; no elijas otro incremento.

No crees commits o tags, no hagas push ni publiques releases. La skill gobierna versiones; no sustituye el flujo de PR o publicación.
