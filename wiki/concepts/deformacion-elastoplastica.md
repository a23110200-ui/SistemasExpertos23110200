---
title: Deformación elastoplástica
type: concept
created: 2026-09-18
updated: 2026-09-18
aliases: comportamiento elastoplástico, plastificación
fuentes:
  - "[[proyecto-titulacion]]"
  - "[[springback-doblez-lamina]]"
  - "[[acero-inoxidable-410-recocido]]"
---

# Deformación elastoplástica

Comportamiento de un metal sometido a carga por encima del **límite de fluencia
(σy)**: la deformación total combina una componente **elástica** (reversible,
responsable del [[springback]]) y una **plástica** (permanente). Es el principio
físico del enderezado: corregir la geometría doblado la pieza más allá de su
fluencia.

## Flexión en tres puntos (sección rectangular b×t)

- Momento de inicio de fluencia: **My = σy·(b·t²)/6**
- Momento plástico total: **Mp = σy·(b·t²)/4**
- Con claro L y carga central F (Mmáx = F·L/4):
  - **Fy = 2·σy·b·t²/(3·L)**
  - **Fp = σy·b·t²/L**

Ejemplos del protocolo (AISI 410, b = 8 mm, t = 1.8 mm, L = 30 mm, σy = 400
N/mm²): Fy = 230.4 N, Fp = 345.6 N. Caso templado conservador (σy = 1000 N/mm²,
b = 20 mm, t = 2.0 mm, L = 20 mm): Fp = 4000 N.

## Fenómenos de ciclado

- **Efecto Bauschinger**: al cargar en sentido opuesto a una plastificación
  previa, el límite de fluencia aparente disminuye.
- **Herencia de esfuerzos**: cada ciclo deja esfuerzos residuales que condicionan
  el siguiente (lit. de enderezado por rodillos, Zhu et al.). Consecuencia
  práctica: acotar el número de iteraciones y **agrupar correcciones por
  sentido** de doblez.

## Límite de integridad de la pieza

Debe operarse en régimen de **flexión** y no de indentación: p = F/(b·w) < σy.
Con F = 3000 N, b = 8 mm, w = 6 mm → p = 62.5 N/mm² (bien por debajo de la
fluencia del acero).

## Relaciones

- [[springback]] · [[sobrecurvatura]] · [[acero-inoxidable-410]] ·
  [[proyecto-enderezado-automatico-rotores]] · [[enderezado-rotores]]