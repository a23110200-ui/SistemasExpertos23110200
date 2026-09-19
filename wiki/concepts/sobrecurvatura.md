---
title: Sobrecurvatura
type: concept
created: 2026-09-18
updated: 2026-09-18
aliases: overbend, sobrecurvatura de compensación, overbending
fuentes:
  - "[[springback-doblez-lamina]]"
  - "[[proyecto-titulacion]]"
---

# Sobrecurvatura (overbend)

Compensación del [[springback]] doblando la pieza **más allá** del ángulo/curvatura
deseados, de modo que al soltar la carga recupere la geometría final buscada.

## Formulaciones

- Prensa plegadora (ángulos): **αpunch = αdeseado / (1 + 3·Re·R/(E·t))**
- Rotor (curvaturas, flexión pura): **1/Raplicada = 1/Rdeseada + 3·σy/(E·t)**
  (el término de compensación **no depende del ancho** de la zona deformada:
  la recuperación es 3·σy/(E·t) y solo depende del material y el espesor).

## Magnitud

- Evaluación AISI 410 recocido (σy = 400, E = 190 000 N/mm², t = 1.8 mm):
  3·σy/(E·t) = 3.51×10⁻³ mm⁻¹ ⇒ radio de recuperación ≈ 285 mm.
- La compensación **domina el cálculo** frente a la corrección permanente
  buscada: la sobrecarrera del actuador es de 3 a 5 veces la corrección (0.3–1.0
  mm de runout ⇒ carrera útil de 10–20 mm).
- Recocido reduce el springback hasta ~50 %; sistemas CNC con medición angular en
  línea alcanzan ±0.2°.

## En el dominio

El modelo opera con un σy nominal en la primera iteración y lo **identifica
experimentalmente** con el residual medido (el σy real de cada rotor no es
publicado por el fabricante). Es la pieza central del lazo iterativo del
[[proyecto-enderezado-automatico-rotores]].

## Relaciones

- [[springback]] · [[deformacion-elastoplastica]] · [[acero-inoxidable-410]] ·
  [[proyecto-enderezado-automatico-rotores]]