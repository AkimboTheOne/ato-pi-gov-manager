# GovMan AI

**GovMan AI — Gobierno de Artefactos de Inteligencia Artificial** es un plugin local para gobernar artefactos de IA. Su identidad abarca el ciclo de vida de esos artefactos; su primer dominio implementado son las skills, con procesos y límites humanos para diseñarlas, revisarlas y evolucionarlas. El catálogo crecerá en futuras iteraciones a medida que se definan capacidades concretas.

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

Las skills pueden invocarse directamente; la coordinadora enruta según la etapa pertinente. El proceso aplica **Preguntar → Eliminar → Simplificar → Acelerar → Automatizar** sin forzar las cinco fases en cambios menores.

### Convención de skills

Los nombres usan `ato-gov-skill-<capacidad>` y coinciden exactamente con el directorio. La descripción de cada `SKILL.md` indica el objetivo y cuándo aplica. Las skills pueden invocarse directamente; su selección implícita se rige por `agents/openai.yaml`. La coordinadora es la entrada general para tareas y enruta a una sola fase. `info` es terminal para consultas de inventario; `audit` requiere invocación explícita para no competir con la coordinadora ni las fases.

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
└── ato-gov-skill-automate/SKILL.md + reference.md
```

`FOUNDATION.md` contiene los fundamentos generales del plugin y `AGENTS.md` las reglas locales del repositorio. El charter, la política de memoria y la doctrina operativa del dominio de skills viven dentro de `skills/ato-gov-skill-governance/`. `plugin.json` define el manifiesto portable. `.codex-plugin/plugin.json` declara las skills para Codex y mantiene su identidad y presentación sincronizadas. Cada `agents/openai.yaml` define la interfaz y habilita selección implícita en Codex.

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
