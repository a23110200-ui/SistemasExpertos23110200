# Bitácora de la Wiki

Registro cronológico, solo append. Cada entrada usa el prefijo:
`## [AAAA-MM-DD] tipo | Título`

Tipos usados: `ingest`, `query`, `lint`, `init`, `schema`.

---

## [2026-09-18] init | Estructura inicial de la wiki

- Se crea la estructura base del patrón LLM Wiki: `wiki/{entities,concepts,sources,schema}`.
- Se define `AGENTS.md` como capa de esquema (convenciones + flujos INGEST/QUERY/LINT).
- Se crean `wiki/index.md` y `wiki/log.md` como navegación y bitácora.
- Idioma de la wiki: español. Dominio del proyecto: por definir.

## [2026-09-18] ingest | Ingesta inicial de Clippings (8 fuentes)

Dominio identificado a partir de las fuentes: **enderezado automático de rotores
de freno de disco de bicicleta** (titulación de Gerardo Monárrez Gallegos).

- Fuentes ingeridas (8) → `wiki/sources/`.
- Entidades creadas (13) → `wiki/entities/` (persona, institución, proyecto,
  componente, material, fabricantes, marcas de rotor, productos).
- Conceptos creados (11) → `wiki/concepts/` (triangulación láser, runout,
  springback, sobrecurvatura, deformación elastoplástica, DTV, EMA, diagnóstico
  vibracional, enderezado, medición sin contacto, actuador lineal).
- Se actualiza `wiki/index.md`.
- Pendiente: definir vocabulario controlado en `wiki/schema/` (tipo de octava de
  la ontología).