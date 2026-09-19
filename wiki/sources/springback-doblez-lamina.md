---
title: Springback en doblez de lámina metálica
type: source
created: 2026-09-18
updated: 2026-09-18
source_file: "Clippings/Springback in sheet metal bending.md"
tipo_documento: Referencia técnica (MechDatum)
autor: MechDatum
institucion: ""
fecha: 2026
url: "https://mechdatum.com/en/manufacturing/springback-sheet-metal/"
---

# Springback en doblez de lámina metálica

Referencia técnica sobre el [[springback]] (recuperación elástica) en el doblez
de lámina: el ángulo final queda abierto respecto al del punzón, requiriendo
[[sobrecurvatura]] (overbending) para compensar.

## Síntesis

- El springback libera la componente elástica al retirar la carga: el radio
  aumenta y el ángulo se abre. Típico 2°–10° en aceros al carbono y aluminio
  para 90° con R/t ≈ 1.
- Factor de recuperación: Ks = (180° − αf) / (180° − αi).
- Parámetros dominantes: límite de fluencia (mayor σy ⇒ mayor springback),
  módulo de Young (inversamente proporcional), relación R/t (mayor ⇒ mayor),
  ángulo de doblez, espesor y dirección de laminado (anisotropía ~1°).

## Valores por material (R/t = 1, V-die, 90°)

| Material | Springback típico |
|---|---|
| Acero al carbono S235 | 2°–3° |
| Acero inoxidable AISI 304 | 5°–8° (alto endurecimiento) |
| Aluminio 6061-T6 / 7075-T6 | 6°–12° (más con R/t=2) |
| Latón C26000 | 1°–3° |
| Titanio Ti-6Al-4V | hasta 14°–15° |

## Fórmulas útiles

- Fórmula simplificada de compensación:
  αpunch = αdeseado / (1 + 3·Re·R / (E·t))
- Tolerancia alcanzable del doblez: ±0.5°; sistemas CNC con medición angular en
  línea: ±0.2°.
- Variación de σy de ±10% entre lotes ⇒ +1° a 2° de springback.
- Recocido: reduce el springback hasta ~50% pero no lo elimina.

## Relevancia para el dominio

- Misma física que la [[sobrecurvatura]] del rotor: la corrección elástica
  domina el cálculo (factor 3–5× en el proyecto). La variabilidad de σy entre
  lotes/marcas es la justificación del **lazo iterativo con ganancia adaptativa**.

## Relaciones

- [[springback]] · [[sobrecurvatura]] · [[deformacion-elastoplastica]]
- [[acero-inoxidable-410]] · [[proyecto-enderezado-automatico-rotores]]