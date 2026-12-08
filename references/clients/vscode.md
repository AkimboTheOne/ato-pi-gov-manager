# VS Code: referencia local de skills

Resumen local de la referencia oficial de Agent Skills para VS Code consultada el 8 de diciembre de 2026. Es la referencia principal de gobierno para VS Code; consulta la fuente web solo para compatibilidad con el harness y la versión instalada.

## Contrato y ubicaciones

`SKILL.md` usa Markdown con YAML frontmatter. `name` y `description` son obligatorios; el nombre debe coincidir con el directorio, usar minúsculas, números y guiones, y tener hasta 64 caracteres. La descripción puede tener hasta 1024 caracteres y debe explicar qué hace la skill y cuándo aplica.

Las rutas dependen del harness: Copilot usa `.github/skills/` y `~/.copilot/skills/`; Codex usa `.agents/skills/` y `~/.agents/skills/`. Las extensiones pueden declarar skills mediante `chatSkills` en `package.json`.

## Extensiones de VS Code/Copilot

Campos como `argument-hint`, `user-invocable`, `disable-model-invocation` y `context: fork` son opciones específicas del harness. El contexto separado es experimental. No los incluyas en el frontmatter canónico salvo que el destino los requiera; prueba la skill en el harness objetivo.

## Licencia y reutilización

El repositorio oficial de documentación de VS Code licencia su documentación bajo [Creative Commons Attribution 3.0 United States](https://github.com/microsoft/vscode-docs/blob/main/LICENSE.md) y su código bajo MIT. La licencia CC se refiere al contenido documental, no al producto VS Code ni a las skills de terceros.

## Fuente en línea — consulta excepcional

- [Agent Skills reference](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference): formato, ubicaciones, campos y extensiones.
- [Use Agent Skills in VS Code](https://code.visualstudio.com/docs/agent-customization/agent-skills): creación, instalación y uso.
