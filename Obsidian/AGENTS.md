# Esquema de la Wiki (patrón LLM Wiki)

Este archivo es la **capa de esquema**: define cómo se estructura y mantiene
el conocimiento. Co-evoluciona con el uso: cada vez que se descubra una
convención útil, se agrega aquí.

## Arquitectura (3 capas)

1. **Fuentes sin procesar** — documentos inmutables. El agente lee de ellas
   pero nunca las modifica. Hoy: la carpeta `Clippings/` (salida del clipper
   de Obsidian). Es la fuente de verdad.
2. **La wiki** — carpeta `wiki/` con archivos markdown generados por LLM:
   resúmenes, páginas de entidades, conceptos, síntesis. El LLM la escribe y
   mantiene; tú la lees (por ejemplo en Obsidian).
3. **El esquema** — este archivo `AGENTS.md`. Le dice al LLM cómo se organiza
   la wiki, qué convenciones seguir y qué flujos ejecutar (ingesta, consulta,
   lint).

## Estructura de directorios

```
wiki/
├── entities/   # Cosas con nombre: personas, orgs, proyectos, eventos, lugares
├── concepts/   # Temas, métodos, definiciones, campos de estudio
├── sources/    # Una página por cada fuente ingerida (proveniencia)
├── schema/     # Vocabulario controlado (etiquetas, tipos, plantillas)
├── index.md    # Catálogo orientado a contenido (se lee primero)
└── log.md      # Bitácora cronológica, solo append
```

## Convenciones de página

- **Frontmatter YAML** al inicio de cada página:
  ```yaml
  ---
  title: Nombre de la página
  type: entity | concept | source | index | schema
  created: AAAA-MM-DD
  updated: AAAA-MM-DD
  fuentes: [enlace a página source]
  ---
  ```
- Usar **wikilinks** `[[enlace]]` para conectar páginas. El grafo de enlaces
  es el "índice de búsqueda" de la wiki.
- Cada párrafo debe derivarse de alguna fuente rastreable; citar con wikilink
  a la página `source`.
- Marcas opcionales de estado: `estado: en-progreso | verificado | superado`.

### Tipos de página

- **entities/** — resumen con alias, de qué trata, páginas source que lo
  mencionan, y enlaces a entidades/conceptos relacionados.
- **concepts/** — definición, contexto, relación con otros conceptos y con
  fuentes.
- **sources/** — una por fuente ingerida, con `source_file` en frontmatter y
  el contenido original. Es el ancla de proveniencia.

## Flujos de trabajo

### INGEST
Se agrega una fuente a `Clippings/` y se pide procesarla. Flujo estándar:
1. Leer la fuente completa.
2. Discutir 2-3 ideas clave con el usuario.
3. Escribir la página `source` en `wiki/sources/`.
4. Crear/actualizar las páginas de `entities/` y `concepts/` que toque.
5. Actualizar `wiki/index.md`.
6. Anotar la entrada en `wiki/log.md`.

Se prefiere ingerir una fuente a la vez y verificar con el usuario.

### QUERY
1. Leer `wiki/index.md` para localizar páginas relevantes.
2. Leer esas páginas.
3. Sintetizar respuesta con citaciones a `[[sources/...]]`.

Buenas respuestas (análisis, comparaciones, conexiones) se **archivan como
páginas nuevas** en la wiki para que el conocimiento componga.

### LINT
Revisar periódicamente la salud de la wiki:
- Contradicciones entre páginas.
- Afirmaciones que una fuente más nueva superó.
- Páginas huérfanas (sin enlaces entrantes) y enlaces rotos.
- Conceptos importantes sin página propia.
- Huecos de datos que se podrían llenar con búsqueda web.

## index.md y log.md

- **`wiki/index.md`** — catálogo orientado a contenido. Se actualiza en cada
  ingesta. Lista cada página con enlace y resumen de una línea, por categoría.
- **`wiki/log.md`** — solo append. Cada entrada empieza con prefijo consistente
  `## [AAAA-MM-DD] tipo | Título` para que sea parseable con herramientas como
  `grep "^## \[" log.md`.