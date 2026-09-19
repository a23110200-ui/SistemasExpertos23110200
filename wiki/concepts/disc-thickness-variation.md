---
title: Disc Thickness Variation (DTV)
type: concept
created: 2026-09-18
updated: 2026-09-18
aliases: variación de espesor, DTV
fuentes:
  - "[[medicion-espesor-discos-freno-dtv]]"
  - "[[proyecto-titulacion]]"
---

# Disc Thickness Variation (DTV)

Variación del espesor de un disco de freno a lo largo de su circunferencia.
Cuando el espesor no es uniforme, las pastillas pierden contacto con el disco
durante el giro, lo que **reduce la eficiencia de frenado** y produce pulsación;
el desgaste de la pista se acentúa.

## Medición

- Se mide **sin contacto** ([[medicion-sin-contacto]]) con sensores **capacitivos**
  en pares enfrentados (principio diferencial) mientras el disco gira → perfil de
  espesor sobre toda la circunferencia y multipista.
- La desviación periférica puede combinarse con la excentricidad (runout) para
  mapear el estado del disco (sistemas comerciales: [[capancdt-dtv]], Keyence,
  Greening).

## Relevancia para el dominio

En el disco **automotriz** la ventana nominal–mínimo es de varios mm y permite
rectificar. En el [[rotor-freno-disco-bicicleta]] la ventana es de **décimas de
mm** (1.5–2.0 mm nominal vs ~1.5 mm mínimo), de modo que la corrección viable es
la geométrica por deformación, no el mecanizado.

## Relaciones

- [[capancdt-dtv]] · [[medicion-sin-contacto]] · [[rotor-freno-disco-bicicleta]] ·
  [[proyecto-enderezado-automatico-rotores]]