# Versionado de GovMan AI

Esta referencia describe las convenciones actuales de este plugin. No las impongas a otros repositorios: vuelve a determinar su política y fuente de verdad para cada tarea.

## Ámbitos y fuentes

| Ámbito | Fuente de versión | Representaciones o reglas relacionadas |
|---|---|---|
| Plugin `ato-gov-man` | `VERSION` en la raíz del repositorio | Debe concordar con `plugin.json` y `.codex-plugin/plugin.json`; el validador local comprueba la sincronía. |
| Skill gobernada | `VERSION` en la raíz de su carpeta | Cada skill lleva una versión independiente; no agregues `version` al frontmatter de `SKILL.md`. |
| Release del plugin | La versión integrada del plugin | El historial usa tags `vMAJOR.MINOR.PATCH`; valida el tag contra la versión del plugin al revisar una publicación. |
| `AGENTS.md`, plantillas y referencias | No tienen fuente SemVer individual en esta política | No inventes archivos `VERSION` ni versiones independientes. Evalúa su impacto en la skill o plugin que los distribuye. |

La versión del plugin y la de una skill pueden avanzar por separado. Si un cambio de skill altera tanto su contrato propio como la capacidad empaquetada del plugin, evalúa ambos ámbitos por separado.

## Interpretación del impacto

- Usa el contrato visible del artefacto: capacidades del paquete, nombres y activadores de skills, comportamiento descrito, formatos de salida y convenciones que consumidores del plugin necesitan.
- Una skill nueva compatible suele justificar `MINOR` en el plugin y una versión inicial independiente para esa skill. Un cambio compatible a una skill existente puede justificar `PATCH` o `MINOR` según el contrato afectado.
- Reserva `MAJOR` para incompatibilidades respaldadas por evidencia. En versiones `0.y.z`, busca la política específica del proyecto y no asumas que toda modificación es incompatible.
- Cambios editoriales sin efecto en el contrato no requieren automáticamente un incremento. Determina el impacto por ámbito y por comportamiento, no solo por tipo de archivo.

## SemVer 2.0.0

Valida `MAJOR.MINOR.PATCH`, con prerelease opcional (`-alpha.1`) y build metadata opcional (`+build.5`). Los componentes numéricos no llevan ceros iniciales salvo `0`; los identificadores de prerelease o build deben ser segmentos no vacíos, separados por puntos y con caracteres ASCII alfanuméricos o guiones. Los identificadores de prerelease solo numéricos tampoco llevan ceros iniciales. Una prerelease tiene menor precedencia que su versión final y el build metadata no altera la precedencia. El prefijo `v` corresponde al tag Git, no a la cadena SemVer. Consulta la [especificación SemVer 2.0.0](https://semver.org/spec/v2.0.0.html) si surge una regla de precedencia o formato dudosa.
