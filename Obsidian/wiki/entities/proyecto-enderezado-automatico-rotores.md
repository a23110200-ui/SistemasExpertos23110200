---
title: Proyecto de enderezado automático de rotores
type: entity
created: 2026-09-18
updated: 2026-09-18
aliases: Prototipo mecatrónico de enderezado, TT de rotores, Proyecto de titulación
estado: en-progreso
fuentes:
  - "[[proyecto-titulacion]]"
---

# Prototipo mecatrónico para el enderezado automático de rotores

Proyecto de titulación de [[gerardo-monarrez-gallegos]] en el [[ceti]]:

> **Prototipo mecatrónico para el enderezado automático de rotores de freno de
> disco para bicicleta mediante medición láser y deformación plástica
> controlada.**

## Objetivo

Diseñar e implementar un prototipo que mida y enderece
[[rotor-freno-disco-bicicleta]] mediante un lazo cerrado de medición láser
([[triangulacion-laser]]) y [[deformacion-elastoplastica]] controlada.

## Arquitectura

- **Medición**: [[sensor-laser-fsd22]] sincronizado con codificador angular →
  perfil de [[runout]] r(θ) + descomposición armónica.
- **Posicionamiento angular**: motor paso a paso Nema 23 con codificador
  (3.2 N·m, 3200 pasos/rev con microstep 1/16 ⇒ 0.1125°/paso ⇒ arco
  0.177 mm a r = 90 mm).
- **Actuación**: [[actuador-lineal-electrico]] de 3 kN sobre guía lineal, con
  celda de carga (límite de fuerza por software).
- **Estructura**: bastidor en PTR soldado con triangulación; adaptadores
  intercambiables 6 tornillos y Center Lock.
- **Control**: lazo cerrado externo de geometría (medir → calcular → corregir →
  re-medir) sobre lazos internos angular y lineal.

## Datos de diseño

- Criterio de aceptación: residual ≤ 0.10 mm (H3).
- Resolución de medición < 0.05 mm (H1); precisión angular < 2°.
- Espesor 1.5–2.0 mm; diámetro 140–220 mm.
- Presupuesto: 13 400 – 21 100 MXN. Cronograma: ago 2026 – abr 2027.
- Etapa actual: fundamentación teórica y definición de requisitos (ago–oct 2026).

## Línea argumental (brecha que ocupa)

Los sistemas industriales miden sin corregir ([[capancdt-dtv]]), los talleres
automotrices corrigen removiendo material (inviable en bicicleta por la ventana
de espesor), y el nicho de bicicleta es exclusivamente manual
([[park-tool]]). El prototipo ocupa el espacio vacío: corrección por flexión
plástica sin remoción, en lazo cerrado y a bajo costo.

## Relaciones

- [[gerardo-monarrez-gallegos]] · [[ceti]] · [[rotor-freno-disco-bicicleta]]
- [[sensor-laser-fsd22]] · [[acero-inoxidable-410]]
- [[triangulacion-laser]] · [[runout]] · [[springback]] · [[sobrecurvatura]] ·
  [[deformacion-elastoplastica]] · [[enderezado-rotores]] ·
  [[actuador-lineal-electrico]]