---
title: Triangulación láser azul a través del fuego (Hoehler y Smith, NIST)
type: source
created: 2026-09-18
updated: 2026-09-18
source_file: "Clippings/Laser triangulation.md"
tipo_documento: Artículo de investigación (NIST)
autor: Matthew S. Hoehler, Christopher M. Smith
institucion: National Institute of Standards and Technology (NIST)
fecha: 2016
url: "https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=920007"
---

# Triangulación láser azul a través del fuego (Hoehler y Smith, NIST)

Estudio de viabilidad del uso de **sensores de triangulación láser azul (405 nm)**
para medir desplazamiento de un objetivo situado detrás o cerca de llamas de
difusión de gas natural, en ensayos de fuego estructural.

## Síntesis

- Los láseres rojo/IR (620–750 nm) fallan en objetivos incandescentes (la
  radiación del objetivo supera la señal). El láser azul-violeta (405 nm)
  resuelve este problema.
- El sensor evaluado fue un Micro-Epsilon ILD 1700-750BL: rango 750 mm,
  standoff 200 mm, resolución 0.05 mm, linealidad 0.75 mm, tear rate 2500 Hz.
- **Extinción**: el hollín del gas natural (limpio) no redujo la señal de forma
  medible.
- **Distorsión**: los gradientes térmicos desvían el haz (beam steering /
  refracción); el error de medición es aproximadamente normal, con media ≈ 0 y
  desviación estándar que **crece linealmente** con la distancia flama–objetivo
  (Dt). La σ es máxima cerca de la punta de la flama (H/Fh = 1.0); la flama
  "flicker" ~12 Hz.
- **Promediado temporal**: una ventana móvil de 4 s reduce la incertidumbre
  combinada a < 0.1 mm, suficiente para ensayos de fuego estructural.

## Relevancia para el dominio

Confirma que la [[triangulacion-laser]] es robusta incluso con gradientes
térmicos extremos, y que el **promediado temporal** y el **filtrado** de señales
son herramientas clave para controlar el ruido de medición por desviación del
haz (mismo principio que el promediado de múltiples vueltas del rotor en el
[[proyecto-enderezado-automatico-rotores]]).

## Relaciones

- [[triangulacion-laser]] · [[medicion-sin-contacto]]
- [[micro-epsilon]] · [[nist]]
- [[runout]] (procesamiento de señal)