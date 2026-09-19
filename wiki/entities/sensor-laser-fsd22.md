---
title: Sensor de desplazamiento láser FSD22
type: entity
created: 2026-09-18
updated: 2026-09-18
aliases: Sensor láser serie FSD22, FSD22
fuentes:
  - "[[proyecto-titulacion]]"
---

# Sensor de desplazamiento láser FSD22

Sensor de [[triangulacion-laser]] CMOS de alta precisión de la serie FSD22,
seleccionado para el subsistema de medición del
[[proyecto-enderezado-automatico-rotores]].

## Características usadas en diseño

- Salidas analógicas: lazo de corriente 4–20 mA y tensión 0–5 V.
- Orientado a medición de espesor y planitud.
- Con un rango de 100 mm: el ADC de 12 bits del MCU daría Δd = 0.0244 mm
  (≈ resolución objetivo 0.05 mm, sin margen); el ADC externo de 16 bits sobre el
  lazo de corriente da Δd = 0.0015 mm → margen holgado.

## Relaciones

- [[triangulacion-laser]] · [[proyecto-enderezado-automatico-rotores]] · [[runout]]