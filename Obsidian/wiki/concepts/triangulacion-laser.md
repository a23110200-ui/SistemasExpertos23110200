---
title: Triangulación láser
type: concept
created: 2026-09-18
updated: 2026-09-18
aliases: LTS, sensor de triangulación láser, triangulación óptica
fuentes:
  - "[[sensor-triangulacion-aplicaciones-vibracionales]]"
  - "[[triangulacion-laser-azul-traves-fuego]]"
  - "[[proyecto-titulacion]]"
---

# Triangulación láser

Método de [[medicion-sin-contacto]] de distancia/desplazamiento de una
superficie, basado en geometría simple: un láser proyecta un punto sobre el
objetivo y la luz difundida pasa por una lente colectora hacia un detector
sensible a la posición (PSD o matriz CMOS). La posición del punto luminoso en el
detector es función de la distancia sensor–superficie.

## Componentes

Láser (emisor), lente colectora, detector (PSD/CMOS) y electrónica de
acondicionamiento con linealización interna de la respuesta no lineal.

## Parámetros característicos

- **Punto de trabajo (standoff)**: distancia nominal; hay un rango muerto donde
  no se mide.
- **Rango de medición**: excursión admisible.
- **Resolución**: menor cambio de distancia detectable.
- **Repetibilidad** y **periodo de muestreo** (velocidad de barrido).

## Comportamiento y límites

- Superficie con reflectividad mínima ≈ 10 %; el controlador adapta la
  intensidad del spot.
- Actúa como **filtro pasa-bajos**: por la relación Ẍ = −(2πf)²·X, a frecuencias
  altas la componente de desplazamiento cae por debajo de la resolución
  (24 Hz del [[analisis-modal-experimental]]).
- El láser **azul (405 nm)** evita que la radiación de objetivos incandescentes
  ahogue la señal y tolera gradientes térmicos (refracción/beam steering),
  compensables con promediado temporal.
- Sensor: resolución hasta 1 µm (rango corto) o 0.05 mm (rango 750 mm).

## En el dominio

Es el principio de medición del [[sensor-laser-fsd22]] y del perfil de
[[runout]] r(θ) del [[proyecto-enderezado-automatico-rotores]].

## Relaciones

- [[medicion-sin-contacto]] · [[analisis-modal-experimental]] ·
  [[diagnostico-vibracional]] · [[runout]]
- [[sensor-laser-fsd22]] · [[micro-epsilon]] · [[nist]]