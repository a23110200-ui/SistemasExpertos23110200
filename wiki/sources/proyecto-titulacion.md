---
title: Protocolo de titulación — Enderezado automático de rotores
type: source
created: 2026-09-18
updated: 2026-09-18
source_file: "Clippings/Proyecto de titulacion.md"
tipo_documento: Protocolo de proyecto de titulación
autor: Gerardo Monárrez Gallegos
institucion: CETI
fecha: 2026-09 (septiembre de 2026)
url: ""
---

# Protocolo de titulación — Enderezado automático de rotores

Protocolo del proyecto de titulación de [[gerardo-monarrez-gallegos]] (Ingeniería
Mecatrónica, [[ceti]]). Es **la fuente central del dominio**: define el proyecto
[[proyecto-enderezado-automatico-rotores]].

## Síntesis

Diseño e implementación de un prototipo mecatrónico para el **enderezado
automático de rotores de freno de disco de bicicleta** fabricados en acero
inoxidable, mediante un lazo cerrado de medición láser y deformación plástica
controlada.

## Elementos clave

- **Medición**: sensor de desplazamiento láser por triangulación (serie
  [[sensor-laser-fsd22]]) sincronizado con codificador angular; resolución
  objetivo < 0.05 mm; cálculo del perfil de [[runout]] r(θ) y descomposición
  armónica para separar error de montaje de defecto local.
- **Corrección**: actuador lineal eléctrico de 3 kN que aplica flexión plástica
  localizada; la sobrecarrera se calcula con el modelo de [[sobrecurvatura]].
- **Modelo**: [[deformacion-elastoplastica]] y [[springback]] del acero
  martensítico [[acero-inoxidable-410]].
- **Control**: [[enderezado-rotores]] iterativo (medir → calcular → corregir →
  re-medir) con ganancia adaptativa; criterio de aceptación: residual ≤ 0.10 mm;
  máximo 5 iteraciones por punto.
- **Montaje**: adaptadores intercambiables de 6 tornillos y Center Lock;
  diámetros 140–220 mm; espesores 1.5–2.0 mm.

## Especificaciones y datos duros

- Tolerancia objetivo: desviación lateral residual ≤ 0.10 mm (~1/3 de la
  aceptable en taller, ~2× la resolución del sensor).
- Cálculo del actuador (flexión en tres puntos): caso nominal Fy = 230.4 N,
  Fp = 345.6 N; caso conservador templado Fp = 4000 N; con zapata b = 8 mm y
  claro L = 30 mm en escenario templado, Fp cae a 1067 N (dentro del rango del
  actuador de 3 kN).
- Cadena de adquisición: ADC externo de 16 bits sobre lazo 4–20 mA →
  Δd = 0.0015 mm (vs 0.0244 mm con el ADC de 12 bits del MCU).
- Moldada de identidad de pieza: presión de contacto p = F/(b·w) = 62.5 N/mm²
  (régimen de flexión, no indentación).
- Presupuesto: 13 400 – 21 100 MXN (punto medio ≈ 17 000 MXN).
- Cronograma: ago 2026 – abr 2027; hitos: protocolo/coloquio dic 2026, reporte
  final abr 2027.
- Referencias citadas: Micro-Epsilon ([[capancdt-dtv]]), [[park-tool]], MakeItFrom
  ([[acero-inoxidable-410]]), Zhu et al. 2024/2025 (enderezado por rodillos),
  Feedback Sports, SRAM.

## Hipótesis (H1–H4)

1. El sistema láser + codificador cuantifica el runout con resolución < 0.05 mm
   y precisión angular mejor a 2°.
2. Un actuador de 3 kN produce deformación plástica controlada sin reducir el
   espesor bajo el mínimo del fabricante.
3. El modelo elastoplástico predice la recuperación elástica y deja el residual
   < 0.10 mm en ≤ 5 iteraciones por punto.
4. La corrección no introduce variación de espesor detectable en la pista.

## Relaciones

- [[gerardo-monarrez-gallegos]] · [[ceti]] · [[proyecto-enderezado-automatico-rotores]]
- [[rotor-freno-disco-bicicleta]] · [[acero-inoxidable-410]]
- [[micro-epsilon]] · [[sensor-laser-fsd22]] · [[capancdt-dtv]] · [[park-tool]]
- [[triangulacion-laser]] · [[runout]] · [[deformacion-elastoplastica]] ·
  [[springback]] · [[sobrecurvatura]] · [[enderezado-rotores]] ·
  [[actuador-lineal-electrico]]