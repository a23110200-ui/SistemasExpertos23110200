---
title: Actuador lineal eléctrico
type: concept
created: 2026-09-18
updated: 2026-09-18
aliases: actuador eléctrico, linear actuator
fuentes:
  - "[[actuador-lineal-10000n-aliexpress]]"
  - "[[proyecto-titulacion]]"
---

# Actuador lineal eléctrico

Dispositivo electromecánico que convierte el giro de un motor DC en movimiento
lineal (típicamente vía husillo/tornillo o piñón-tornillo sinfín). Se
especifica por **fuerza máxima**, **velocidad de avance** y **carrera**.

## Comportamiento característico

- Relación inversa **fuerza–velocidad** (más fuerza ⇒ menos velocidad). Ejemplo
  de catálogo (12 V DC, versions de motor):
  - 10 000 N a 5 mm/s · 7 000 N a 8 mm/s · 5 000 N a 12 mm/s ·
    3 000 N a 22 mm/s · 2 000 N a 33 mm/s · 1 500 N a 60 mm/s.
- Construcción impermeable/a prueba de polvo para ambientes abiertos.

## Selección para el prototipo

- Fuerza requerida: 230–4000 N según escenario (cálculo de
  [[deformacion-elastoplastica]]) ⇒ se elige un actuador de **3 kN** en recorrido
  corto, con zapata b = 8 mm y claro L = 30 mm en el escenario templado
  (Fp = 1067 N).
- Carrera útil pequeña: runout a corregir de 0.3–1.0 mm y sobrecarrera de
  [[sobrecurvatura]] factor 3–5 ⇒ carrera de 10–20 mm (recorrido corto ⇒ más
  rígido y económico).
- Protección: celda de carga en serie con el punto de contacto (límite de fuerza
  por software) y tope mecánico.

## Relaciones

- [[actuador-lineal-10000n-aliexpress]] ·
  [[proyecto-enderezado-automatico-rotores]] · [[deformacion-elastoplastica]]