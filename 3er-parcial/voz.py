"""Voz: micrófono → texto (SpeechRecognition) y texto → voz (pyttsx3).

Todo es opcional: si falta una librería o no hay micrófono, las funciones avisan con
ErrorVoz y el resto del programa sigue funcionando (se puede escribir en lugar de dictar).

Instalación:  pip install SpeechRecognition pyttsx3 pyaudio
El reconocimiento usa el servicio gratuito de Google, así que necesita internet.
"""
from __future__ import annotations

import threading

try:
    import speech_recognition as sr
except ImportError:  # pragma: no cover
    sr = None

try:
    import pyttsx3
except ImportError:  # pragma: no cover
    pyttsx3 = None

IDIOMA = "es-MX"


class ErrorVoz(Exception):
    """Problema con el micrófono, el reconocimiento o la síntesis de voz."""


# ───────────────────────── estado ─────────────────────────

def estado_microfono() -> tuple[bool, str]:
    if sr is None:
        return False, "Falta SpeechRecognition (pip install SpeechRecognition)."
    try:
        nombres = sr.Microphone.list_microphone_names()
    except AttributeError:
        return False, "Falta PyAudio para usar el micrófono (pip install pyaudio)."
    except Exception as fallo:
        return False, f"No se pudo revisar el micrófono: {fallo}"
    if not nombres:
        return False, "No se encontró ningún micrófono."
    return True, "Micrófono listo."


def estado_voz() -> tuple[bool, str]:
    if pyttsx3 is None:
        return False, "Falta pyttsx3 (pip install pyttsx3)."
    return True, "Síntesis de voz lista."


# ───────────────────────── voz → texto ─────────────────────────

def escuchar(idioma: str = IDIOMA, espera: float = 6, limite_frase: float = 12) -> str:
    """Graba una frase y la devuelve como texto. Bloquea hasta terminar (úsalo en un hilo)."""
    ok, motivo = estado_microfono()
    if not ok:
        raise ErrorVoz(motivo)
    reconocedor = sr.Recognizer()
    try:
        with sr.Microphone() as fuente:
            reconocedor.adjust_for_ambient_noise(fuente, duration=0.5)
            try:
                audio = reconocedor.listen(fuente, timeout=espera, phrase_time_limit=limite_frase)
            except sr.WaitTimeoutError:
                raise ErrorVoz("No escuché nada; intenta de nuevo.")
    except OSError as fallo:
        raise ErrorVoz(f"No pude abrir el micrófono: {fallo}")
    try:
        return reconocedor.recognize_google(audio, language=idioma)
    except sr.UnknownValueError:
        raise ErrorVoz("No entendí lo que dijiste.")
    except sr.RequestError as fallo:
        raise ErrorVoz(f"No pude contactar el servicio de reconocimiento (¿hay internet?): {fallo}")


# ───────────────────────── texto → voz ─────────────────────────

_SIMBOLOS = (("↔", " si y solo si "), ("→", " entonces "), ("∧", " y "), ("∨", " o "), ("¬", "no "))


def para_hablar(texto: str) -> str:
    """Cambia los símbolos lógicos por palabras para que se lean bien."""
    for simbolo, palabra in _SIMBOLOS:
        texto = texto.replace(simbolo, palabra)
    return " ".join(texto.split())


def _elegir_voz_es(motor) -> None:
    for v in motor.getProperty("voices"):
        etiqueta = (v.name + " " + " ".join(str(x) for x in (v.languages or []))).lower()
        if "spanish" in etiqueta or "español" in etiqueta or "es_" in etiqueta or "es-" in etiqueta:
            motor.setProperty("voice", v.id)
            return


def hablar(texto: str, bloquear: bool = False) -> threading.Thread:
    """Dice el texto en voz alta. Por defecto corre en otro hilo para no congelar la ventana."""
    if pyttsx3 is None:
        raise ErrorVoz(estado_voz()[1])
    frase = para_hablar(texto)

    def tarea():
        try:
            motor = pyttsx3.init()  # se crea uno por frase: reusar el motor da problemas en Windows
            _elegir_voz_es(motor)
            motor.setProperty("rate", 170)
            motor.say(frase)
            motor.runAndWait()
            motor.stop()
        except Exception:
            pass  # si falla la síntesis, la respuesta igual queda escrita en pantalla

    hilo = threading.Thread(target=tarea, daemon=True)
    hilo.start()
    if bloquear:
        hilo.join()
    return hilo
