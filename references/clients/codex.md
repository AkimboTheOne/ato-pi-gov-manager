# Codex: referencia local de skills

Resumen local de la documentación oficial consultada el 8 de diciembre de 2026. Es la referencia principal de gobierno para Codex; consulta la fuente en línea solo si se necesita confirmar rutas, ajustes o comportamiento de una versión concreta.

## Contrato y descubrimiento

Una skill es una carpeta con `SKILL.md` y, opcionalmente, `scripts/`, `references/` y `assets/`. `SKILL.md` contiene `name` y `description` en YAML frontmatter y las instrucciones en Markdown. Codex muestra primero metadatos y ruta, y lee las instrucciones cuando selecciona la skill. Puede haber invocación explícita o implícita según descripción y configuración.

Para skills locales, Codex descubre `.agents/skills/` en el repositorio y `~/.agents/skills/` para el usuario. Conserva la carpeta completa si distribuyes recursos junto a `SKILL.md`.

## Metadatos del paquete OpenAI

Un plugin puede distribuir una o más skills. `agents/openai.yaml` es opcional y configura presentación, política de invocación o dependencias; no forma parte del frontmatter portable de Agent Skills.

## Licencia y reutilización

Las páginas de documentación citadas no muestran una licencia abierta para reutilizar su texto. Los servicios y sitios de OpenAI se rigen por sus [Terms of Use](https://openai.com/policies/terms-of-use/); esa referencia no es una licencia abierta para copiar la documentación. Esta ficha es un resumen atribuido, no una reproducción de esas páginas.

## Fuente en línea — consulta excepcional

- [Build skills](https://learn.chatgpt.com/docs/build-skills): rutas, carga, interfaz y plugins.
- [Skills en OpenAI Plugins](https://developers.openai.com/plugins/concepts/skills): relación entre la skill y el servidor MCP.
