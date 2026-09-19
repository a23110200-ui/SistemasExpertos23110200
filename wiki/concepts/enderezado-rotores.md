---
title: Enderezado de rotores (truing)
type: concept
created: 2026-09-18
updated: 2026-09-18
aliases: truing de rotores, enderezado, rotor truing
fuentes:
  - "[[cuando-reemplazar-rotores-bicicleta]]"
  - "[[proyecto-titulacion]]"
---

# Enderezado de rotores (truing)

Corrección de la deformación lateral ([[runout]]) de un rotor de freno mediante
**flexión plástica** ([[deformacion-elastoplastica]]) en los puntos defectuosos,
sin remoción de material.

## Estado del arte manual ([[park-tool]])

- Medición: indicador de carátula (resolución 0.01 mm) sobre centrador de rueda.
- Corrección: horquilla DT-2.2 con flexión manual.
- Criterio de aceptación: **cualitativo** ("desviación menor que el grosor de
  una tarjeta") — sin registro, sin dosificar la fuerza, dependiente del
  operador.

## Reglas prácticas (mantenimiento)

- Se puede hacer "truing" a un alabeo **menor** (< 0.5 mm), con buena
  condición de espesor y sin contaminación.
- Reemplazo inmediato: espesor en el mínimo, alabeo severo, grietas, surcos
  profundos, contaminación no recuperable, o alabeo recurrente.
- Truing no restaura espesor ni corrige contaminación.

## Propuesta automatizada (el proyecto)

Sustituye el criterio visual por un **lazo cerrado**:
medir → calcular sobrecurvatura ([[sobrecurvatura]]) → aplicar con actuador →
re-medir, hasta residual ≤ 0.10 mm, con ganancia adaptativa y exclusión por
inspección previa (criterio de inclusión de muestra).

## Relaciones

- [[rotor-freno-disco-bicicleta]] · [[park-tool]] · [[runout]] ·
  [[deformacion-elastoplastica]] · [[sobrecurvatura]] ·
  [[proyecto-enderezado-automatico-rotores]]
- [[cuando-reemplazar-rotores-bicicleta]]