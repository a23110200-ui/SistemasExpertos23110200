---
title: Diagnóstico vibracional
type: concept
created: 2026-09-18
updated: 2026-09-18
aliases: monitoreo de condición, condition monitoring, vibrational diagnostics
fuentes:
  - "[[sensor-triangulacion-aplicaciones-vibracionales]]"
---

# Diagnóstico vibracional

Monitoreo del estado de salud de máquinas rotatorias mediante la detección e
identificación de fallas incipientes a partir de la señal de vibración:
desbalance, desalineación, fallas de rodamientos y de engranes.

## Técnicas de procesamiento

- **Order tracking** y **time synchronous average**: eliminan la influencia de la
  velocidad de rotación.
- **Demodulación de amplitud y frecuencia**: detección de fallas de engrane.
- **Envelope analysis**: fallas de rodamientos.

## El LTS como transductor

- Desbalance: la componente 1× (frecuencia de rotación) se identifica bien a
  30–40 Hz, se pierde a 45–48 Hz en el rotor usado (bajo desbalance).
- Falla de engrane: la frecuencia de engrane (99 Hz; 0.087 µm en desplazamiento)
  queda por debajo de la resolución de 1 µm del sensor ⇒ las técnicas basadas en
  esa frecuencia no aplican.
- El LTS se comporta como **filtro pasa-bajos**; su rango operativo depende de la
  resolución del sensor y de la amplitud de respuesta del sistema (mejora en
  condiciones de velocidad crítica o alto desbalance).

## Relaciones

- [[analisis-modal-experimental]] · [[triangulacion-laser]] ·
  [[sensor-triangulacion-aplicaciones-vibracionales]]