# Árbol Semántico (tableau)

Escribes reglas y hechos en español, el programa las convierte a lógica proposicional, arma el tableau
suponiendo que todas son verdaderas y te dice en qué condiciones se cumplen.

## Cómo correrlo

    python interfaz.py

(Pruebas del motor: `python pruebas.py`.)

## Qué entiende

| Texto | Símbolo |
|---|---|
| `y` | ∧ |
| `o` | ∨ |
| `no` | ¬ |
| `si … entonces …` | → |
| `… si y solo si …` | ↔ |

- Una regla o hecho por línea (`Es de día` es un hecho).
- Misma frase = mismo átomo (sin importar mayúsculas, acentos o comas). `no voy a trabajar` es ¬q, no un átomo nuevo.
- Precedencia: ↔ < → < ∨ < ∧ (la salida lleva paréntesis donde hace falta).

## Reglas de expansión

- Sin ramificar: ∧, ¬∨, ¬→, ¬¬
- Ramifican: ∨, →, ↔, ¬∧, ¬↔

Primero se aplican las que no ramifican y luego las que sí, en el orden en que aparecen las reglas.
Una rama se cierra (✕) cuando tiene un átomo y su negación. Las ramas abiertas (○) se listan como
asignaciones (`p = V, q = V, r = F`); un átomo que no aparece en la rama queda como `libre`.
Si todas las ramas cierran, la base es inconsistente.

## Interfaz

- **Agregar**: pega tus reglas, `Guardar Reglas` (o Ctrl+Enter). `Cargar ejemplo` pone el caso del video.
- **Reglas**: lista con su fórmula, y botón para eliminar.
- **Árbol Semántico**: marca qué reglas incluir, usa `◀ Paso / Paso ▶` para ver cómo crece el árbol,
  `Zoom`, `Ajustar a Pantalla`. Arrastra para moverte, Ctrl + rueda para zoom.

Las reglas se guardan en `proposiciones.json` (solo se lee el texto original, así que también carga los JSON de la versión anterior).
