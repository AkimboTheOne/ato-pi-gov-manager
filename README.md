# GovMan AI

**GovMan AI — Gobierno de Artefactos de Inteligencia Artificial** es un plugin local para gobernar artefactos de IA. Sus dominios implementados son las skills, los archivos `AGENTS.md` y el versionado SemVer de sus artefactos, con procesos y límites humanos para diseñarlos, mantenerlos y revisarlos.

## Capacidades actuales

| Skill | Responsabilidad |
|---|---|
| `ato-gov-skill-info` | Informa capacidades y límites actuales del plugin. |
| `ato-gov-skill-governance` | Entrada automática; coordina y enruta solicitudes sobre skills. |
| `ato-gov-skill-audit` | Auditoría explícita y de solo lectura del conjunto de skills; entrega un informe listo para convertir en plan. |
| `ato-gov-skill-question` | Valida necesidad, alcance, alternativas y riesgo. |
| `ato-gov-skill-eliminate` | Identifica duplicación y complejidad que puede retirarse. |
| `ato-gov-skill-simplify` | Simplifica estructura e instrucciones de skills. |
| `ato-gov-skill-accelerate` | Optimiza procesos estables con fricción medible. |
| `ato-gov-skill-automate` | Evalúa preparación, límites y supervisión de automatización. |
| `ato-gov-agents-governance` | Coordina solicitudes sobre archivos `AGENTS.md` y enruta a una sola fase. |
| `ato-gov-agents-audit` | Audita de solo lectura el conjunto `AGENTS.md` del proyecto. |
| `ato-gov-agents-question` | Valida necesidad, responsable, clientes, alcance y riesgos. |
| `ato-gov-agents-eliminate` | Identifica duplicación o reglas innecesarias entre niveles. |
| `ato-gov-agents-simplify` | Diseña y simplifica guías y plantillas raíz o anidadas. |
| `ato-gov-agents-accelerate` | Reduce fricción medible en un proceso de mantenimiento estable. |
| `ato-gov-agents-automate` | Evalúa automatización con límites y supervisión humana. |
| `ato-gov-semver` | Infiere y valida versiones SemVer del plugin y sus artefactos de gobierno. |

Las skills pueden invocarse directamente; cada coordinadora enruta una vez según el dominio y la fase pertinente. **Preguntar → Eliminar → Simplificar → Acelerar → Automatizar** expresa prioridad entre decisiones, no un flujo obligatorio: se omiten fases que no cambien el resultado y no se bloquean tareas acotadas para recorrerlas todas. La auditoría integral es explícita y de solo lectura.

### Convención de skills

Las skills de dominio usan los prefijos `ato-gov-skill-<capacidad>` y `ato-gov-agents-<capacidad>`; `ato-gov-semver` es transversal a ambos. Los nombres coinciden exactamente con el directorio. La descripción de cada `SKILL.md` indica el objetivo y cuándo aplica. Las skills pueden invocarse directamente; su selección implícita se rige por `agents/openai.yaml`. Cada coordinadora atiende un dominio y enruta a una sola fase. `info` es terminal para consultas de inventario; ambas skills `audit` requieren invocación explícita para no competir con la coordinación ni las fases.

## Idioma y criterio editorial

El español es el idioma predeterminado para la prosa operativa dirigida a quienes mantienen este proyecto. Se puede elegir otro idioma para una audiencia concreta; los nombres de archivos, campos de frontmatter, claves de metadata, comandos, APIs y valores consumidos por herramientas conservan su forma estable, normalmente en inglés. Mantenemos una fuente canónica para cada guía operativa y traducimos solo cuando haya una audiencia que lo necesite.

## Estructura

```text
plugin.json
skills/ato-gov-skill-governance/references/doctrine.md
skills/
├── ato-gov-skill-info/SKILL.md
├── ato-gov-skill-governance/{SKILL.md, charter.md, memory/, references/doctrine.md}
├── ato-gov-skill-audit/{SKILL.md, VERSION, agents/openai.yaml}
├── ato-gov-skill-question/SKILL.md + reference.md
├── ato-gov-skill-eliminate/SKILL.md + reference.md
├── ato-gov-skill-simplify/SKILL.md + reference.md
├── ato-gov-skill-accelerate/SKILL.md + reference.md
├── ato-gov-skill-automate/SKILL.md + reference.md
├── ato-gov-agents-*/{SKILL.md, VERSION, agents/openai.yaml}
├── ato-gov-semver/{SKILL.md, VERSION, agents/openai.yaml, references/govman-policy.md}
└── templates/{skill-charter.template.md, agents-md/}
```

`FOUNDATION.md` contiene los fundamentos generales del plugin y `AGENTS.md` las reglas locales del repositorio. La doctrina operativa de cada dominio vive junto a su coordinadora. Las plantillas raíz y anidada se encuentran en `skills/templates/agents-md/`; la referencia multicliente está en `references/clients/agents-md.md`. `plugin.json` define el manifiesto portable. `.codex-plugin/plugin.json` declara las skills para Codex y mantiene su identidad y presentación sincronizadas. Cada `agents/openai.yaml` define la interfaz y política de invocación en Codex.

## Límites y evolución

GovMan ofrece orientación y enrutamiento; no es un runtime ni aplica políticas automáticamente. Mantiene supervisión humana, alcance delegado y trazabilidad. Nuevos dominios solo se incorporarán cuando exista una necesidad concreta, un contrato claro y una separación útil respecto de las capacidades actuales.

Para revisar la integridad estática del paquete, ejecuta `python3 scripts/validate_plugin.py`. Los escenarios conductuales sirven como guía de revisión humana y no simulan la activación real del host.

### Validar las skills con Skill Creator

El validador oficial `quick_validate.py` pertenece al entorno de Codex y requiere PyYAML. Para ejecutarlo con dependencias aisladas del Python del sistema:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
```

Localiza `quick_validate.py` en la instalación de Skill Creator del host y pásale su ruta:

```bash
export SKILL_CREATOR_VALIDATOR_PATH="${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-creator/scripts/quick_validate.py"
.venv/bin/python "$SKILL_CREATOR_VALIDATOR_PATH" skills/ato-gov-skill-governance
```

Usa `.venv/bin/python` para el validador; PyYAML es una dependencia de desarrollo y no forma parte del plugin instalado.
