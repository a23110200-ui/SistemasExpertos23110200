---
title: Sensor de triangulación láser para análisis vibratorio y diagnóstico (Soave et al., 2020)
type: source
created: 2026-09-18
updated: 2026-09-18
source_file: "Clippings/A laser triangulation sensor for vibrational structural analysis and diagnostics - Elia Soave, Gianluca D'Elia, Emiliano Mucchi, 2020.md"
tipo_documento: Artículo de investigación (Measurement and Control)
autor: Elia Soave, Gianluca D'Elia, Emiliano Mucchi
institucion: MechLav, Ferrara Technopole
fecha: 2020
url: "https://journals.sagepub.com/doi/10.1177/0020294019877484"
---

# Sensor de triangulación láser para análisis vibratorio (Soave et al., 2020)

Artículo que compara el uso de un **sensor de triangulación láser (LTS)** frente
a **acelerómetros piezoeléctricos** para dos aplicaciones clásicas de análisis
vibracional: [[analisis-modal-experimental]] (EMA) y [[diagnostico-vibracional]]
de máquinas rotatorias.

## Síntesis

El LTS mide desplazamiento dinámico sin contacto, con ventajas industriales
(montaje/desmontaje rápidos, sin daño a superficie, sin efecto de masa) y menor
costo que el vibrómetro láser Doppler. Su principal limitación es actuar como
**filtro pasa-bajos**: la resolución limita la amplitud mínima detectable y, por
la relación aceleración–desplazamiento en el dominio de la frecuencia
(Ẍ = −(2πf)²·X), a frecuencias altas la componente desplazamiento cae por
debajo de la resolución del sensor.

## Datos del sensor usado (Micro-Epsilon Opto NCDT 1610-20)

- Rango de medición: 20 mm (de 55 a 75 mm)
- Resolución: 1 µm
- Sensibilidad: 1 V/mm
- Peso: 250 g (favorable para montaje en brazo robótico)

## Resultados principales

- **EMA**: el LTS detectó solo el primer modo (120.3 Hz); MAC = 0.98 vs.
  acelerómetro; el 2.º modo (502.1 Hz) no se detectó por baja amplitud de
  desplazamiento (0.025 µm < 1 µm). Válido en el rango de baja frecuencia y en
  condiciones de empotramiento (no en apoyo libre por amplitud).
- **Uniaxialidad**: el LTS mide en una sola dirección a la vez, a diferencia del
  acelerómetro triaxial.
- **Rotor desbalanceado**: la frecuencia de rotación (1×) se identifica bien a
  30–40 Hz, pero se pierde a 45–48 Hz.
- **Falla de engrane (pulido de diente)**: la frecuencia de engrane (99 Hz,
  0.087 µm en desplazamiento) no es detectable; toda la cadena de técnicas de
  diagnóstico basadas en esa frecuencia (order tracking, time synchronous
  average, demodulación) queda fuera de alcance del LTS.

## Conclusión relevante

El LTS es una alternativa válida al acelerómetro en **baja frecuencia**, con
mejor costo y operación; su límite real está en la relación
resolución/frecuencia, no en el tipo de sensor.

## Relaciones

- [[triangulacion-laser]] · [[medicion-sin-contacto]] · [[analisis-modal-experimental]] ·
  [[diagnostico-vibracional]]
- [[micro-epsilon]]
- [[proyecto-enderezado-automatico-rotores]]