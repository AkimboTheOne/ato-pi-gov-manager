# Compatibilidad de clientes

Guía de adaptación para skills portables entre ChatGPT/Codex, GitHub Copilot, VS Code y Kiro. Resume documentación oficial consultada el 8 de diciembre de 2026. Las rutas, opciones y disponibilidad cambian por producto, harness, versión y política de workspace; confirma la documentación enlazada antes de distribuir o diagnosticar una skill.

Para gobernar un cliente concreto, usa primero su [referencia local resumida](../clients/README.md). Las fuentes web que figuran allí se reservan para comprobar cambios recientes o excepciones de versión.

## Mínimo común denominador

Para una skill fuente que deba poder adaptarse a los cuatro entornos, conserva solo el contrato portable de Agent Skills:

1. Una carpeta propia por skill con un único `SKILL.md`.
2. `SKILL.md` en Markdown UTF-8, con frontmatter YAML entre delimitadores `---` y luego el cuerpo Markdown.
3. Los únicos campos de frontmatter necesarios en la fuente portable son `name` y `description`. Mantén `name` de 1–64 caracteres, en minúsculas ASCII, números y guiones simples; sin guiones al principio, al final ni consecutivos; debe coincidir con el directorio. Mantén `description` entre 1–1024 caracteres y explica qué hace la skill y cuándo aplica.
4. Redacta instrucciones claras, acotadas y ejecutables por el agente; enlaza recursos opcionales mediante rutas relativas desde la carpeta de la skill y conserva la carpeta completa al distribuirla.
5. Mantén el cuerpo y los recursos independientes del host: no des por supuestos comandos, herramientas, rutas, permisos, selección automática ni semántica de ejecución que no estén declarados y adaptados para el entorno objetivo.

La plantilla portable mínima es:

```markdown
---
name: skill-name
description: Describe qué hace la skill y cuándo debe usarse.
---

# Instrucciones

Procedimiento en Markdown.
```

La activación implícita y las rutas de descubrimiento pertenecen al cliente. La distribución portable requiere adaptar ubicación o empaquetado sin alterar este núcleo. Las carpetas `scripts/`, `references/` y `assets/` son opcionales según Agent Skills; cada host puede limitar cómo accede a determinados tipos de archivo o herramientas. Para máximo alcance, prioriza Markdown enlazado y comprueba cada recurso en el harness destino.

## Diferencias por entorno

| Entorno | Descubrimiento y distribución documentados | Adaptaciones específicas; no asumir portabilidad |
|---|---|---|
| ChatGPT | Skills se crean, instalan, comparten o suben desde la interfaz de Skills. Una skill subida incluye archivos de soporte y se analiza antes de habilitarse; disponibilidad y permisos dependen del plan y la administración del workspace. Las skills también pueden distribuirse dentro de un plugin. | La UI, permisos de workspace, análisis de cargas y plugin son mecanismos de producto, no campos del estándar. En plugins de OpenAI, `agents/openai.yaml` define interfaz, política de invocación y dependencias; es metadato del paquete, no parte del `SKILL.md` portable. |
| Codex | Skills locales del proyecto en `.agents/skills/<name>/`; de usuario en `~/.agents/skills/<name>/`. Codex también distribuye skills como plugins. | `agents/openai.yaml` puede definir interfaz, invocación implícita y dependencias MCP. No mezclar ese contrato de distribución con el frontmatter portable. La configuración y la disponibilidad del entorno siguen aplicando. |
| GitHub Copilot | Para proyecto acepta `.github/skills/`, `.claude/skills/` y `.agents/skills/`; para usuario, `~/.copilot/skills/` y `~/.agents/skills/`. La cobertura exacta depende de Copilot CLI, GitHub, IDE y harness. | GitHub documenta campos como `allowed-tools` y `argument-hint`; VS Code también documenta `user-invocable`, `disable-model-invocation` y `context`. Sus efectos son propios del cliente. En particular, `allowed-tools` puede afectar confirmaciones de herramientas y no reemplaza los permisos del host. |
| VS Code | La ubicación depende del harness seleccionado. Copilot usa `.github/skills/` y `~/.copilot/skills/`; la integración de Codex usa `.agents/skills/` y `~/.agents/skills/`. Las extensiones pueden registrar skills mediante `chatSkills` en `package.json`. | `argument-hint`, `user-invocable`, `disable-model-invocation` y `context: fork` son opciones del harness Copilot/VS Code; la ejecución en contexto separado es experimental y requiere soporte/configuración. No introducirlas en la fuente portable salvo necesidad explícita del destino. |
| Kiro | Skills de workspace en `.kiro/skills/` y globales en `~/.kiro/skills/`. Kiro CLI 3.7.1 o posterior también descubre `.agents/skills/` y `~/.agents/skills/`. Kiro Web/Mobile tienen alcance de configuración distinto; la sincronización cloud de carpetas locales `.kiro` es opt-in. | Los agentes personalizados pueden necesitar referencias explícitas `skill://` en `resources`. `$ARGUMENTS` y `${N}` son sustituciones de argumentos documentadas solo para CLI. Kiro Crew y otros modos pueden definir `triggers` o `always`; no son campos del mínimo portable ni aplican necesariamente al resto de Kiro. |

## Política de adaptación

- Mantén una fuente canónica con el mínimo común denominador. Añade metadatos, directorios de descubrimiento o configuración solo en el empaquetado/adaptador del producto que los requiera.
- No añadas por defecto campos opcionales del estándar: cada campo debe responder a una necesidad real y estar soportado en los destinos elegidos.
- Trata las extensiones fuera del estándar como no portables, aunque varios clientes las ofrezcan. `allowed-tools` es experimental según Agent Skills y los clientes difieren en su interpretación y relación con permisos.
- Si una extensión cambia activación, permisos, herramientas, argumentos o aislamiento, conserva el comportamiento portable en el cuerpo y documenta la variante en una capa del host; no presentes esa variante como garantía transversal.
- Comprueba estructura, referencias y flujo en cada harness objetivo. La especificación compartida no garantiza que una ubicación sea descubierta ni que una instrucción o script se ejecute igual en todos los productos.

## Fuentes oficiales

- [Agent Skills: Specification](https://agentskills.io/specification): formato, campos y estructura portable.
- [OpenAI: Build skills](https://learn.chatgpt.com/docs/build-skills): ChatGPT y Codex, descubrimiento, carpetas, plugins y `agents/openai.yaml`.
- [OpenAI Help: Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt): disponibilidad, carga, administración y permisos en ChatGPT.
- [GitHub Docs: Adding agent skills for Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills): formato, rutas, recursos y `allowed-tools` en CLI.
- [GitHub Docs: Copilot customization cheat sheet](https://docs.github.com/en/copilot/reference/customization-cheat-sheet): rutas de skills por superficie Copilot.
- [VS Code: Agent Skills reference](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference): harnesses, rutas, campos adicionales y extensiones.
- [VS Code: Use Agent Skills](https://code.visualstudio.com/docs/agent-customization/agent-skills): creación, instalación, activación y recursos.
- [Kiro: Agent Skills](https://kiro.dev/docs/skills/): contrato, campos compatibles, rutas y carga progresiva.
- [Kiro CLI: Agent Skills](https://kiro.dev/docs/cli/skills/): cobertura de CLI y comportamiento específico de Kiro.
