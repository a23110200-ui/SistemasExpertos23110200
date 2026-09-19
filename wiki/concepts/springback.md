---
title: Springback (recuperación elástica)
type: concept
created: 2026-09-18
updated: 2026-09-18
aliases: recuperación elástica, elastic recovery, springback
fuentes:
  - "[[springback-doblez-lamina]]"
  - "[[proyecto-titulacion]]"
---

# Springback (recuperación elástica)

Deformación que la pieza recupera al retirar la carga tras un doblez con
transformado plástico: la componente **elástica** de la deformación se relaja, el
radio aumenta y el ángulo se abre. Es inherente al conformado en frío y obliga a
doblado adicional ([[sobrecurvatura]]) para lograr la geometría deseada.

## Cuantificación

- Factor de recuperación: Ks = (180° − αf) / (180° − αi), con αf el ángulo final
  y αi el impuesto por la herramienta.
- Compensación en prensa: **αpunch = αdeseado / (1 + 3·Re·R / (E·t))**, con Re =
  límite de fluencia, E = módulo de Young, R = radio y t = espesor.
- En el rotor (modelo de curvaturas): **1/Raplicada = 1/Rdeseada + 3·σy/(E·t)**.

## Parámetros dominantes

| Parámetro | Efecto |
|---|---|
| Límite de fluencia σy (Re) | más σy ⇒ más springback |
| Módulo de Young E | inversamente proporcional |
| Radio/espesor R/t | mayor R/t ⇒ mayor recuperación |
| Ángulo de doblez | el springback absoluto crece con el ángulo |
| Espesor t | a igual radio, menor t ⇒ más springback |
| Dirección de laminado | hasta ~1° de diferencia (anisotropía) |

Valores típicos (90°, R/t=1): acero al carbono S235 2°–3°; inox 304 5°–8°;
aluminio 6061-T6 8°; titanio Ti-6Al-4V hasta 14°.

## Variabilidad

- σy varía ±10% entre lotes ⇒ ±1° a 2° de springback.
- El recocido reduce el springback hasta ~50 % pero no lo elimina.
- En el rotor, la condición de tratamiento es desconocida en cada pieza ⇒ el
  [[proyecto-enderezado-automatico-rotores]] usa un valor nominal de σy que
  identifica experimentalmente con la primera iteración (ganancia adaptativa).

## Relaciones

- [[sobrecurvatura]] · [[deformacion-elastoplastica]] · [[acero-inoxidable-410]]
- [[springback-doblez-lamina]] · [[proyecto-enderezado-automatico-rotores]]