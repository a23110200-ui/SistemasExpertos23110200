---
title: Runout (deformación lateral)
type: concept
created: 2026-09-18
updated: 2026-09-18
aliases: lateral runout, deformación lateral, desviación lateral
fuentes:
  - "[[proyecto-titulacion]]"
  - "[[cuando-reemplazar-rotores-bicicleta]]"
---

# Runout (deformación lateral)

Desviación axial del plano de un disco respecto a su eje de giro. En los
[[rotor-freno-disco-bicicleta]] provoca rozamiento con las pastillas, ruido,
desgaste irregular y arrastre parásito.

## Formalización (del protocolo)

- Perfil de deformación: **r(θ) = d(θ) − d̄** (lectura del sensor menos el valor
  medio de la revolución; el valor medio es el plano nominal, depende del montaje).
- Magnitud total: **Runout total = máx[r(θ)] − mín[r(θ)]**.
- **Descomposición armónica** de la serie de Fourier del periodo 2π:
  1.º armónico = plano inclinado (montaje/maza, **no es defecto corregible**);
  2.º armónico = deformación "silla de montar"; armónicos superiores =
  abolladuras localizadas. Separar el error de montaje del defecto local evita
  corregir plásticamente un desalineamiento que no está en la pieza.

## Umbrales

- Aceptable en la práctica de taller: < 0.3–0.5 mm (tolerancias más cerradas en
  sistemas de alta gama).
- Criterio de aceptación del [[proyecto-enderezado-automatico-rotores]]:
  residual ≤ 0.10 mm (~1/3 del umbral práctico, ~2× la resolución del sensor).
- Muestra del proyecto: deformación inicial 0.3–1.5 mm.

## Relaciones

- [[rotor-freno-disco-bicicleta]] · [[proyecto-enderezado-automatico-rotores]]
- [[triangulacion-laser]] · [[enderezado-rotores]]