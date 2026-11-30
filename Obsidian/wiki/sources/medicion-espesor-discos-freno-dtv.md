---
title: Medición de espesor de discos de freno con capaNCDT DTV (Micro-Epsilon)
type: source
created: 2026-09-18
updated: 2026-09-18
source_file: "Clippings/Thickness measurement of brake discs for test benches and road tests.md"
tipo_documento: Comunicado técnico (Micro-Epsilon)
autor: Micro-Epsilon
institucion: Micro-Epsilon Messtechnik
fecha: 2017-07-05
url: "https://www.micro-epsilon.com/newsroom/press/article/thickness-measurement-brake-discs-test-benches-road-tests/"
---

# Medición de espesor de discos de freno con capaNCDT DTV (Micro-Epsilon)

Comunicado sobre el sistema **[[capancdt-dtv]]**: medición por capacitancia,
sin contacto, de la variación de espesor ([[disc-thickness-variation]]) de
discos de freno automotrices en bancos de prueba y pruebas en carretera.

## Síntesis

- **Principio**: pares de sensores capacitivos enfrentados miden el espesor
  desde ambos lados por principio diferencial mientras el disco gira; permite
  multipista y detección de la variación en toda la circunferencia.
- **Aplicación de negocio**: una variación de espesor (DTV) hace que las
  pastillas pierdan contacto con el disco y cae la eficiencia de frenado;
  también produce pulsación.
- **Hardware**: sensor de 4 canales (cada uno en modo independiente) con
  sustrato cerámico para estabilidad térmica; controlador capaNCDT 6220 con
  medición dinámica hasta 5 kHz y salidas Ethernet, EtherCAT o analógicas.
- **Portabilidad**: maleta de medición (controlador de doble canal, sensores,
  kit de montaje y licencia) para verificación de garantías y control de calidad
  en campo; compensación automática para discos perforados y detección de giro
  por evaluación pico a pico.

## Relevancia para el dominio

- Es el principal referente del estado del arte citado en el
  [[proyecto-enderezado-automatico-rotores]]: técnicamente maduro, de alto costo
  y **solo mide, no corrige** — la brecha que ocupa el prototipo de rotor de
  bicicleta.
- Ilustra la alternativa capacitiva a la [[triangulacion-laser]] dentro de la
  [[medicion-sin-contacto]].

## Relaciones

- [[capancdt-dtv]] · [[micro-epsilon]] · [[disc-thickness-variation]]
- [[medicion-sin-contacto]] · [[proyecto-enderezado-automatico-rotores]]