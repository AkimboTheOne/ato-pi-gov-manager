# Referencias

Este directorio se reserva para referencias del plugin compartidas por varios dominios o skills. La doctrina específica de gobernanza de skills y de archivos `AGENTS.md` vive junto a cada skill coordinadora.

Si se incorpora una referencia compartida, debe ser:

- legibles por personas;
- auditables;
- directamente pertinentes para los dominios que la consumen;
- atribuibles a una fuente cuando resuman material externo;
- y lo bastante breves para cargarse de forma intencional.

No agregues grandes corpus de referencia, volcados generados, memoria oculta, contenido orientado a RAG ni infraestructura de recuperación salvo que exista una necesidad operativa explícita y documentada.

Las guías específicas viven junto a la skill que las utiliza. Añade material aquí solo cuando varias skills o dominios lo necesiten y no exista un propietario más preciso.

## Agent Skills

`agentskills.io/` contiene una copia de consulta del overview y la especificación de [Agent Skills](https://agentskills.io/), además de índices para clientes y guías relacionadas. La especificación es la referencia para el contrato portable. Las [referencias locales por cliente](clients/README.md) son el documento principal de gobierno para ChatGPT, Codex, GitHub Copilot, VS Code y Kiro; sus fuentes en línea quedan como consulta excepcional para confirmar cambios o detalles de una versión. `agentskills.io/clients.md` resume la adaptación transversal; `extra.index.md` enlaza guías de autoría, mantenimiento y evaluación que no están copiadas en este repositorio.

Al gobernar una skill, consulta esta copia para los requisitos de formato, usa `clients.md` si debe cubrir varias plataformas y sigue los enlaces del índice cuando la tarea dependa de prácticas de autoría o evaluación. Contrasta con la fuente upstream y con la documentación del host cuando la decisión dependa de su versión o de una extensión de plataforma. Las reglas locales de ATO —incluidos `VERSION` y los metadatos de interfaz de Codex— complementan el estándar; no se atribuyen a Agent Skills.

## AGENTS.md

La referencia compartida de [compatibilidad de AGENTS.md por cliente](clients/agents-md.md) resume el descubrimiento documentado en Codex, GitHub Copilot y Gemini CLI cuando se configura para leer ese nombre. No establece una precedencia general ni reemplaza la documentación vigente del cliente.
