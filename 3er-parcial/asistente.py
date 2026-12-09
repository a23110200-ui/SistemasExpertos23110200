"""Interpreta lo que el usuario dice (o escribe) y lo convierte en una acción.

Funciona con texto puro, así que sirve igual para voz y para teclado, y se puede probar
sin micrófono. Frases que entiende (no importan mayúsculas ni acentos):

  regla si llueve entonces no voy a trabajar      → guarda una regla
  hecho es de día                                  → guarda un hecho
  pregunta voy a trabajar   /   ¿voy a trabajar?   → encadenamiento hacia atrás
  deduce   /   qué se concluye                     → encadenamiento hacia adelante
  lista las reglas                                 → lee las reglas guardadas
  borra todas las reglas                           → pide confirmación y borra

Sin palabra clave: si tiene «si … entonces» o «si y solo si» se toma como regla; si no,
como hecho.
"""
from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass

import encadenamiento
import proposiciones as logica
import voz


@dataclass
class Respuesta:
    tipo: str         # regla | hecho | pregunta | adelante | lista | confirmar_borrado | error
    texto: str        # lo que se muestra
    voz: str          # lo que se dice en voz alta
    ok: bool = True


def _plano(texto: str) -> str:
    """Minúsculas y sin acentos, conservando el largo (para poder recortar el original)."""
    return "".join(unicodedata.normalize("NFD", c)[0] for c in texto.lower())


PATRON_REGLA = re.compile(r"^\s*(?:agrega(?:r)?\s+(?:la\s+|una\s+|nueva\s+)?|nueva\s+|guarda(?:r)?\s+(?:la\s+|una\s+)?)?regla\b[\s:,.-]*")
PATRON_HECHO = re.compile(r"^\s*(?:agrega(?:r)?\s+(?:el\s+|un\s+|nuevo\s+)?|nuevo\s+|guarda(?:r)?\s+(?:el\s+|un\s+)?)?hecho\b[\s:,.-]*")
PATRON_PREGUNTA = re.compile(
    r"^\s*(?:pregunta|pregunto|meta|demuestra(?:me)?|demostrar|(?:se\s+)?pued(?:e|o|es)\s+demostrar(?:se)?(?:\s+que)?"
    r"|es\s+(?:verdad|cierto)\s+que)\b[\s:,.-]*")
PATRON_ADELANTE = re.compile(r"^\s*(?:deduce|deducir|deduccion|que\s+se\s+concluye|que\s+concluyes|que\s+puedes\s+concluir"
                             r"|(?:encadenamiento\s+)?hacia\s+adelante)\b")
PATRON_LISTA = re.compile(r"^\s*(?:lista|lee|dime|muestra|muestrame|cuales|que)\b.*\breglas\b")
PATRON_BORRAR = re.compile(r"^\s*(?:borra|borrar|elimina|eliminar|limpia|limpiar)\b.*\b(?:todo|todas)\b")


def _despues(patron, original: str, plano: str):
    """Texto original que sigue a la palabra clave, o None si no empieza con ella."""
    m = patron.match(plano)
    return original[m.end():].strip() if m else None


def limpiar_meta(texto: str) -> str:
    """Quita palabras como «pregunta» o «puedes demostrar que» del principio de una meta."""
    original = texto.strip()
    resto = _despues(PATRON_PREGUNTA, original, _plano(original))
    return resto if resto is not None else original


def procesar(texto: str, ids: list[str] | None = None) -> Respuesta:
    original = texto.strip()
    if not original:
        return Respuesta("error", "No escuché ninguna frase.", "No escuché nada.", ok=False)
    plano = _plano(original)

    if PATRON_BORRAR.match(plano):
        return Respuesta("confirmar_borrado", "¿Seguro que quieres borrar todas las reglas?",
                         "¿Seguro que quieres borrar todas las reglas?")
    if PATRON_ADELANTE.match(plano):
        return _adelante(ids)
    if PATRON_LISTA.match(plano):
        return _listar()

    resto = _despues(PATRON_PREGUNTA, original, plano)
    if resto is not None or original.startswith("¿") or original.rstrip().endswith("?"):
        return _preguntar(resto if resto is not None else original, ids)

    resto = _despues(PATRON_HECHO, original, plano)
    if resto is not None:
        return _guardar(resto, "hecho")
    resto = _despues(PATRON_REGLA, original, plano)
    if resto is not None:
        return _guardar(resto, "regla")

    es_regla = plano.startswith("si ") or "entonces" in plano or "si y solo si" in plano
    return _guardar(original, "regla" if es_regla else "hecho")


# ───────────────────────── acciones ─────────────────────────

def _guardar(frase: str, tipo: str) -> Respuesta:
    if not frase:
        pedido = "Dime cuál es " + ("la regla." if tipo == "regla" else "el hecho.")
        return Respuesta("error", pedido, pedido, ok=False)
    res = logica.agregar_regla(frase)
    if res is None:
        return Respuesta("error", f"No encontré ninguna proposición en «{frase}».",
                         "No entendí esa frase.", ok=False)
    # la fórmula se toma de la lista completa para que lleve las letras globales
    rot, formula, _ = next(fila for fila in logica.lineas_reglas() if fila[0] == logica.rotulo(res["id"]))
    es_hecho = encadenamiento.literal_de(logica.almacen[res["id"]]["formula"]) is not None
    nombre, guardado = ("Hecho", "guardado") if es_hecho else ("Regla", "guardada")
    avisos = res["analisis"]["advertencias"]
    texto = f"{nombre} {rot} {guardado}: {formula}   («{frase}»)"
    if avisos:
        texto += "\n  Aviso: " + " ".join(avisos)
    return Respuesta(tipo, texto, f"{nombre} {rot} {guardado}. {frase}.")


def _preguntar(meta: str, ids) -> Respuesta:
    r = encadenamiento.atras(meta, ids)
    texto = "".join(t for t, _ in r.lineas()).rstrip()
    return Respuesta("pregunta", texto, r.hablado(), ok=r.estado in ("demostrada", "refutada", "indeterminada"))


def _adelante(ids) -> Respuesta:
    r = encadenamiento.adelante(ids)
    texto = "".join(t for t, _ in r.lineas()).rstrip()
    return Respuesta("adelante", texto, r.hablado())


def _listar() -> Respuesta:
    filas = logica.lineas_reglas()
    if not filas:
        return Respuesta("lista", "Todavía no hay reglas guardadas.", "Todavía no hay reglas guardadas.")
    texto = "\n".join(f"{rot}: {formula}   («{escrita}»)" for rot, formula, escrita in filas)
    hablado = f"Tengo {len(filas)} reglas. " + ". ".join(
        f"{rot.replace('R', 'Regla ')}: {escrita}" for rot, _, escrita in filas) + "."
    return Respuesta("lista", texto, hablado)
