# Kiro: referencia local de skills

Resumen local de documentación oficial consultada el 8 de diciembre de 2026. Es la referencia principal de gobierno para Kiro; consulta la fuente en línea solo para confirmar soporte en IDE, CLI, Web o Mobile y detalles de versión.

## Contrato y ubicaciones

Kiro documenta skills compatibles con Agent Skills. `SKILL.md` empieza con YAML frontmatter y continúa con instrucciones Markdown. `name` y `description` son obligatorios; `license`, `compatibility` y `metadata` son opcionales. Recursos de apoyo como `scripts/`, `references/` y `assets/` pueden acompañar la skill.

Las skills de workspace viven en `.kiro/skills/` y las globales en `~/.kiro/skills/`. Kiro CLI 3.7.1 o posterior también descubre `.agents/skills/` y `~/.agents/skills/`. Skills cargan metadatos primero e instrucciones y referencias cuando se necesitan.

## Particularidades del host

Los agentes personalizados pueden requerir URIs `skill://` explícitas en `resources`. La sustitución `$ARGUMENTS` y `${N}` está documentada para CLI. Mantén estas opciones fuera del núcleo portable salvo que la skill se adapte a Kiro.

## Licencia y reutilización

La página de [licencia de Kiro](https://kiro.dev/license/) declara que Kiro IDE y Kiro CLI son “AWS Content” sujetos al AWS Customer Agreement o al acuerdo aplicable y a la AWS Intellectual Property License; también indica “All Rights Reserved”. La página no declara una licencia abierta específica para el texto de la documentación. Esta ficha es un resumen atribuido, no una copia de las páginas de Kiro ni una licencia para skills de terceros.

## Fuente en línea — consulta excepcional

- [Agent Skills en Kiro](https://kiro.dev/docs/skills/): contrato, frontmatter, recursos y superficies.
- [Agent Skills en Kiro CLI](https://kiro.dev/docs/cli/skills/): rutas CLI y recursos de agente.
