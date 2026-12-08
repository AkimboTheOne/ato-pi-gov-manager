# Compatibilidad de `AGENTS.md` entre clientes

Consulta de fuentes: 2026-12-08. `AGENTS.md` es Markdown libre y no define campos ni encabezados obligatorios ([formato AGENTS.md](https://agents.md/)). La detección, el ámbito efectivo y la combinación dependen del cliente y, a veces, de la superficie o configuración. Verifica la documentación vigente antes de afirmar compatibilidad.

| Cliente/superficie | Descubrimiento documentado | Implicación para el proyecto |
|---|---|---|
| Codex CLI | Lee instrucciones globales y los archivos hallados desde la raíz del repositorio hasta el directorio actual, en orden raíz a hoja. También contempla nombres alternativos como `AGENTS.override.md`. | Conserva instrucciones raíz compartidas y coloca reglas locales en el directorio que gobiernan. No trates un nombre alternativo como `AGENTS.md` sin confirmar el modo de uso. |
| GitHub Copilot | El soporte depende de la superficie. Copilot CLI y superficies de agente reconocen `AGENTS.md`; algunas experiencias combinan fuentes sin definir precedencia general. | Escribe reglas compatibles entre sí. Documenta la superficie y evita depender de una prioridad universal. |
| Gemini CLI | Usa `GEMINI.md` por defecto; su configuración permite cambiar el nombre o aceptar una lista como `AGENTS.md`. | La compatibilidad requiere configuración explícita del cliente. No afirmes que el archivo se carga por defecto. |

Fuentes primarias: [Codex prompting guide](https://developers.openai.com/cookbook/examples/gpt-5/codex_prompting_guide), [GitHub Copilot custom instructions](https://docs.github.com/en/copilot/concepts/prompting-and-context/custom-instructions), [GitHub Copilot support matrix](https://docs.github.com/en/copilot/reference/custom-instructions-support) y [Gemini CLI context files](https://geminicli.com/docs/cli/gemini-md/).

Esta matriz es una fotografía documental, no una garantía de comportamiento de runtime. Para otros clientes o funciones, confirma el nombre del archivo, su descubrimiento, alcance, precedencia, configuración y límites en documentación vigente y marca lo no verificado.
