# 3er parcial — Encadenamiento y voz

Extiende el programa del 2do parcial (reglas en español → fórmulas → tableau) con:

1. **Encadenamiento hacia adelante** (`encadenamiento.adelante`)
2. **Encadenamiento hacia atrás** (`encadenamiento.atras`)
3. **Interfaz de voz** (`voz.py` + `asistente.py`)

## Cómo correrlo

    pip install -r requirements.txt     # solo hace falta para la voz
    python interfaz.py

Sin las librerías de voz el programa funciona igual (los comandos se pueden escribir).
Pruebas: `python pruebas.py`.

> Windows: si `pip install pyaudio` falla, usa `pip install pipwin` y luego `pipwin install pyaudio`.
> El reconocimiento de voz usa el servicio de Google, así que necesita internet. La voz de respuesta
> (pyttsx3) funciona sin internet y usa una voz en español si tienes una instalada.

## Archivos nuevos

| Archivo | Qué hace |
|---|---|
| `encadenamiento.py` | Motor de los dos encadenamientos |
| `voz.py` | Micrófono → texto (SpeechRecognition) y texto → voz (pyttsx3) |
| `asistente.py` | Convierte lo que dices o escribes en una acción (guardar regla/hecho, preguntar, deducir…) |
| `interfaz.py` | Se agregaron las pestañas **Hacia adelante**, **Hacia atrás** y **Voz**, y el botón 🎤 Dictar en **Agregar** |

El resto (`proposiciones.py`, tableau, pestañas anteriores) sigue igual.

## 1. Hacia adelante

Un **hecho** es una regla que ya es una letra o una letra negada (`p`, `¬q`). Se parte de los hechos y se repasan
las reglas en orden; una regla **se dispara** cuando, con lo que ya se sabe, obliga a que algún átomo sea V o F.
Se muestra el orden, las premisas mínimas de cada disparo y lo que se concluye:

    Hechos de partida
      R3: p = V   (es de día)
    Orden en que se disparan las reglas
      1. R1 (p → q) se dispara porque p es V → q = V
      2. R2 (r → ¬q) se dispara porque q es V → r = F
    Lo que se concluye
      p = V   q = V   r = F

Funciona con cualquier regla (∧, ∨, →, ↔, ¬), no solo `si … entonces`. Si una regla ya no se puede cumplir con lo
conocido, lo avisa como contradicción. Lo que no se puede concluir sale en «No se puede determinar».

## 2. Hacia atrás

Escribe una meta (`¿voy a trabajar?`, `no llueve`, `llueve o voy a trabajar`). El sistema busca reglas que
garanticen la meta; sus premisas pasan a ser submetas, hasta llegar a hechos. Responde una de estas:

- **Se puede demostrar**, con la cadena de reglas y submetas.
- **No se puede demostrar, pero sí lo contrario** (también con la cadena).
- **No se puede demostrar ni lo contrario**, con el motivo (qué submeta falta).
- La meta menciona algo que no aparece en las reglas.

Las metas compuestas (`y`, `o`, `→`, `↔`) se descomponen en submetas. Se evitan ciclos entre reglas.

## 3. Voz

En la pestaña **Voz** presiona 🎤 Hablar y di, por ejemplo:

| Dices | Pasa |
|---|---|
| `regla si llueve entonces no voy a trabajar` | guarda una regla |
| `hecho es de día` | guarda un hecho |
| `pregunta voy a trabajar` / `¿voy a trabajar?` | encadenamiento hacia atrás |
| `deduce` / `qué se concluye` | encadenamiento hacia adelante |
| `lista las reglas` | lee las reglas guardadas |
| `borra todas las reglas` | pide confirmación y borra |

Sin palabra clave, una frase con «si … entonces» se guarda como regla y cualquier otra como hecho.
El sistema responde por escrito y en voz alta (se puede apagar con la casilla). En **Agregar** el botón
🎤 Dictar escribe lo que dices como una línea nueva, y en **Hacia atrás** 🎤 Dictar meta pregunta y contesta en voz.

## Cómo subirlo al repositorio

    git checkout -b 3er-parcial          # o simplemente copia esta carpeta al repo como 3er-parcial/
    git add 3er-parcial
    git commit -m "3er parcial: encadenamiento adelante/atrás e interfaz de voz"
