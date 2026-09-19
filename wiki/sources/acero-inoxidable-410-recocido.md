---
title: Acero inoxidable AISI 410 recocido (MakeItFrom)
type: source
created: 2026-09-18
updated: 2026-09-18
source_file: "Clippings/Annealed 410 Stainless Steel  MakeItFrom.com.md"
tipo_documento: Ficha de materiales (MakeItFrom.com)
autor: MakeItFrom
institucion: ""
fecha: 2020
url: "https://www.makeitfrom.com/material-properties/Annealed-410-Stainless-Steel"
---

# Acero inoxidable AISI 410 recocido (MakeItFrom)

Ficha de propiedades del **[[acero-inoxidable-410]] en condición recocida**
(annealed), acero inoxidable martensítico. Es la fuente de los parámetros
mecánicos que usa el modelo de [[deformacion-elastoplastica]] del
[[proyecto-enderezado-automatico-rotores]].

## Propiedades mecánicas

| Propiedad | Valor |
|---|---|
| Dureza Brinell | 190 |
| Dureza Rockwell B | 84 |
| Módulo elástico (Young) E | 190 GPa |
| Resistencia última (UTS) | 520 MPa |
| Límite de fluencia | 290 MPa |
| Elongación a ruptura | 22 % |
| Reducción de área | 47 % |
| Esfuerzo cortante | 330 MPa |
| Resistencia a fatiga | 190 MPa |
| Relación de Poisson ν | 0.28 |

## Propiedades térmicas y eléctricas

- Conductividad térmica: 30 W/m·K; expansión térmica 11 µm/m·K.
- Calor específico 480 J/kg·K; temperatura máx. de corrosión 390 °C; máx.
  mecánica 710 °C.
- Conductividad eléctrica: 2.9 % IACS.
- Densidad: 7.7 g/cm³. PREN (resistencia a picadura): 13.

## Composición (intervalos, % en peso)

- Fe 83.5–88.4 · Cr 11.5–13.5 · Mn 0–1.0 · Si 0–1.0 · Ni 0–0.75 ·
  C 0.08–0.15 · P 0–0.040 · S 0–0.030

## Relevancia para el dominio

- El protocolo cita el intervalo de fluencia 290–580 MPa para el AISI 410 y usa
  el caso recocido (σy = 400 N/mm²) como valor nominal del modelo.
- El tope templado (σy = 1000 N/mm²) del proyecto coincide con la condición
  templada de la misma serie; la incertidumbre del tratamiento real de cada
  rotor motiva la ganancia adaptativa del lazo de corrección.

## Relaciones

- [[acero-inoxidable-410]] · [[proyecto-enderezado-automatico-rotores]]
- [[deformacion-elastoplastica]] · [[springback]]
- [[rotor-freno-disco-bicicleta]]