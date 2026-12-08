# GitHub Copilot: referencia local de skills

Resumen local de documentación oficial de Copilot consultada el 8 de diciembre de 2026. Es la referencia principal de gobierno para Copilot; consulta los enlaces en línea solo para confirmar cobertura por superficie, permisos o cambios recientes.

## Contrato y ubicaciones

Copilot usa carpetas de skill con `SKILL.md`, frontmatter YAML que incluya `name` y `description`, e instrucciones Markdown. Scripts y otros recursos pueden acompañar la skill y se referencian desde sus instrucciones.

Las ubicaciones documentadas incluyen `.github/skills/`, `.claude/skills/` y `.agents/skills/` en proyectos; y `~/.copilot/skills/` o `~/.agents/skills/` para el usuario. La cobertura depende de la superficie Copilot: CLI, GitHub, app o IDE.

## Campos y permisos

Copilot documenta extensiones como `argument-hint` y `allowed-tools`. No las agregues a la fuente portable por defecto: su semántica depende del host. En CLI, `allowed-tools` no garantiza que cada herramienta no listada pida confirmación; las reglas de permisos existentes también intervienen. Inspecciona skills externas y sus scripts antes de usarlas.

## Licencia y reutilización

GitHub declara que el contenido documental de su repositorio público de Docs se distribuye bajo [Creative Commons Attribution 4.0 (CC BY 4.0)](https://github.com/github/docs/blob/main/LICENSE). Esto se refiere al texto de documentación, no a una licencia de GitHub Copilot ni de las skills incluidas en repositorios de terceros.

## Fuente en línea — consulta excepcional

- [Adding agent skills for Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills): formato, directorios y ejecución.
- [Copilot customization cheat sheet](https://docs.github.com/en/copilot/reference/customization-cheat-sheet): superficies y rutas.
