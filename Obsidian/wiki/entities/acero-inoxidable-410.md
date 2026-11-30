---
title: Acero inoxidable AISI 410
type: entity
created: 2026-09-18
updated: 2026-09-18
aliases: AISI 410, AISI 410 S41000, Stainless Steel 410
fuentes:
  - "[[acero-inoxidable-410-recocido]]"
  - "[[proyecto-titulacion]]"
---

# Acero inoxidable AISI 410

Acero inoxidable **martensítico** (serie 400), usado como referencia del material
de los [[rotor-freno-disco-bicicleta]] (junto con AISI 420). Los fabricantes no
publican la condición de tratamiento, por lo que el
[[proyecto-enderezado-automatico-rotores]] usa un valor nominal de fluencia y lo
corrige experimentalmente.

## Propiedades (condición recocida)

- Límite de fluencia (σy): 290 MPa (recocido); intervalo documentado 290–580 MPa
  según tratamiento; el proyecto usa 400 N/mm² como nominal y 1000 N/mm² como
  caso templado conservador.
- Módulo de Young (E): 190 GPa. Coeficiente de Poisson (ν): 0.28.
- UTS: 520 MPa · Dureza Brinell 190 · Elongación 22 %.
- Densidad 7.7 g/cm³ · PREN 13.
- Composición: Fe 83.5–88.4 · Cr 11.5–13.5 · C 0.08–0.15 %p.

## Relevancia

Alimenta el modelo de [[deformacion-elastoplastica]] y [[springback]] del
prototipo (término de compensación 1/R = 3·σy/(E·t)).

## Relaciones

- [[acero-inoxidable-410-recocido]] · [[proyecto-enderezado-automatico-rotores]]
- [[rotor-freno-disco-bicicleta]] · [[deformacion-elastoplastica]] · [[springback]]