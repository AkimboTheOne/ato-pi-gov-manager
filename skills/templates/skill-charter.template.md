# Plantilla de charter de skill

Este charter es un artefacto complementario de diseño y mantenimiento; Agent Skills no lo exige ni define su formato. No sustituye `SKILL.md`, que contiene los metadatos requeridos y las instrucciones que el agente necesita para realizar la tarea. Inclúyelo junto a una skill solo si aporta valor como documentación auxiliar. Úsalo cuando aclare decisiones relevantes de alcance, responsabilidades o riesgo; omite las secciones que no apliquen. No añadas runtime, herramientas, memoria o controles solo para completar la plantilla.

## Propósito

Este documento ayuda a definir una capacidad reutilizable y sus límites. Agent Skills empaqueta conocimiento especializado e instrucciones para tareas o flujos reconocibles; las carpetas de recursos son opcionales y se cargan cuando el agente las necesita.

La capacidad debería ser:

- comprensible;
- acotada;
- mantenible;
- componible;
- y gobernable en la operación.

---

# Identidad de la skill

## Nombre técnico

`<skill-name>`

Debe coincidir con `name` en `SKILL.md` y con el directorio de la skill.

## Nombre descriptivo

`<nombre legible para personas>`

Debe reflejar el propósito de la skill y ser coherente con su nombre técnico y el título de `SKILL.md`. Si la plataforma objetivo define un campo de nombre visible, mantenlo coherente; en Codex, ese campo puede ser `interface.display_name` en `agents/openai.yaml`.

---

## Idioma y convenciones técnicas

Para este proyecto, usa español como idioma predeterminado para la prosa dirigida a operadores y mantenedores. El repositorio puede contener skills en otros idiomas si su audiencia concreta lo requiere; registra esa decisión en el charter. No elijas inglés solo porque el tema sea técnico.

Mantén en inglés los nombres de archivos y directorios, los campos de frontmatter, las claves de metadata, los comandos, las APIs y los valores de contrato consumidos por herramientas. La prosa y los textos descriptivos de metadata pueden usar el idioma elegido. Conserva en inglés los términos técnicos establecidos cuando su traducción reduzca la precisión o dificulte su reconocimiento.

Mantén una fuente canónica para cada guía operativa. Crea una traducción solo si hay una audiencia que la necesite y evita duplicar documentos completos en varios idiomas si pueden divergir.

---

## Propósito principal

Describe la capacidad operativa reutilizable que esta skill aporta y el problema concreto que resuelve. Mantén el propósito coherente con `description` y las condiciones de uso de `SKILL.md`.

El propósito debe ser:

- explícito;
- acotado;
- significativo en términos operativos.

Evita objetivos vagos.

Una skill debería ayudar a completar una tarea o flujo reconocible con mayor consistencia o conocimiento especializado.

No debería convertirse en una plataforma generalista.

---

## Fuera de alcance

Define explícitamente lo que la skill NO hace.

Ejemplos:

- motor de orquestación;
- runtime autónomo;
- plataforma de flujos de trabajo;
- infraestructura distribuida;
- generación de código genérica;
- memoria persistente oculta.

Si los límites no están claros, la desviación del alcance será inevitable.

---

# Alcance operativo

## Responsabilidades

Enumera las responsabilidades que pertenecen directamente a la skill.

Las responsabilidades deberían ser:

- medibles;
- claras en términos operativos;
- explícitas.

Prefiere capacidades operativas concretas frente a intenciones abstractas.

---

## Fuera del alcance operativo

Enumera las responsabilidades excluidas intencionalmente.

Enumera exclusiones cuando reduzcan ambigüedad; no hace falta listar todas las capacidades que la skill no ofrece.

---

# Restricciones de ingeniería

## Flujo de la skill

Describe las etapas y el orden que requiere la capacidad concreta de la skill. Incluye solo los pasos necesarios y explica las condiciones para continuar, detenerse o solicitar aclaración. Deja el flujo accionable en `SKILL.md`; coloca detalle adicional en referencias solo si hace falta cargarlo por separado.

El orden Preguntar → Eliminar → Simplificar → Acelerar → Automatizar orienta las decisiones de gobernanza de GovMan; no es un flujo obligatorio para todas las skills.

---

## Restricciones de complejidad

La skill debería priorizar:

- comportamiento explícito;
- flujos deterministas;
- memoria legible por personas;
- contexto acotado;
- interfaces sencillas;
- operaciones directas.

Evita:

- estado oculto;
- orquestación recursiva;
- abstracciones innecesarias;
- distribución prematura;
- arquitectura con exceso de orquestación.

---

## Valores arquitectónicos predeterminados

### Preferir

- Markdown y texto sin formato;
- estructuras legibles desde el filesystem;
- patrones de monolito modular;
- contratos explícitos;
- ejecución determinista;
- razonamiento local.

### Requieren justificación explícita

- bases de datos vectoriales;
- pipelines RAG;
- sistemas multiagente;
- memoria distribuida;
- orquestación asíncrona;
- comportamiento autónomo en segundo plano;
- estado persistente oculto.

---

# Límites de runtime (solo si aplica)

## Modelo de ejecución

Describe el comportamiento relevante solo si la skill ejecuta acciones, usa herramientas o cambia estado. No es necesario clasificar cada skill en todas estas dimensiones:

- asistencial;
- consultiva;
- determinista;
- de solo lectura;
- habilitada para escritura;
- interactiva;
- acotada;
- autónoma.

El comportamiento de ejecución debe ser explícito.

---

## Restricciones de escritura (si la skill modifica estado)

Si existen operaciones de escritura:

- requieren intención explícita;
- requieren objetivos acotados;
- requieren auditabilidad;
- requieren reversibilidad siempre que sea posible.

La skill no debe mutar estado oculto en silencio.

---

## Restricciones de memoria (si la skill usa memoria persistente)

La memoria debería ser:

- inspeccionable;
- editable;
- auditable;
- comprensible en términos operativos.

Evita el crecimiento descontrolado de memoria.

Prefiere memoria local y legible por personas.

---

# Gobernanza humana

El agente ejerce control delegado: puede analizar, recomendar y elegir medios dentro del objetivo, alcance y permisos recibidos. No tiene autoridad humana ni puede ampliar la autorización o tratar una recomendación como aprobación. La persona conserva la decisión final y la capacidad de anulación.

El agente ejecuta acciones ya autorizadas dentro del alcance sin pedir aprobación repetida. Aclara los límites ambiguos y aplaza acciones que excedan el alcance o requieran autorización o revisión humana según las políticas aplicables.

Los operadores humanos deben conservar:

- visibilidad;
- capacidad de anulación;
- conocimiento de la ejecución;
- control arquitectónico.

Si las personas no pueden entender qué hace la skill y por qué, la gobernanza ha fallado.

---

# Política de herramientas (si la skill usa herramientas)

## Principios de uso de herramientas

La skill debería:

- minimizar el uso innecesario de herramientas;
- evitar cadenas recursivas de herramientas;
- preferir operaciones deterministas;
- minimizar la complejidad de orquestación.

El uso de herramientas debe mantenerse:

- acotado;
- explicable;
- justificado en términos operativos.

---

# Restricciones de planificación

Antes de introducir una capacidad nueva, pregunta:

- ¿Resuelve un problema real?
- ¿Se puede simplificar?
- ¿Se puede integrar en un comportamiento existente?
- ¿Aumenta la carga cognitiva?
- ¿La complejidad es proporcional al problema?
- ¿Las personas todavía pueden razonar sobre el sistema?
- ¿Introduce sofisticación sin necesidad?

---

# Filosofía ante fallos (si hay ejecución o efectos externos)

La skill debería fallar de forma:

- explícita;
- predecible;
- observable;
- recuperable.

Evita:

- degradación silenciosa;
- reintentos ocultos;
- orquestación encubierta;
- comportamiento opaco en runtime.

La claridad operativa importa más que una fluidez artificial.

---

# Principios de observabilidad (si hay ejecución o efectos externos)

La skill debería preservar:

- visibilidad de la ejecución;
- trazabilidad operativa;
- comportamiento explicable;
- razonamiento determinista cuando sea posible.

Un operador humano debería entender:

- qué ocurrió;
- por qué ocurrió;
- y qué cambió.

---

# Gobernanza de la complejidad

El objetivo no es el minimalismo.

El objetivo es la complejidad controlada.

La sofisticación sin valor operativo es deuda arquitectónica.

---

# Principio final

> El valor de una skill está en hacer más consistente o accesible una tarea mediante conocimiento e instrucciones reutilizables; ese valor debe justificar su costo de contexto y mantenimiento.
