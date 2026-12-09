"""Pruebas rápidas del motor lógico. Se corre con:  python pruebas.py"""
import itertools
import random

import proposiciones as lg

# que las pruebas no toquen proposiciones.json
lg.RUTA_DATOS = lg.RUTA_DATOS.with_name("_pruebas_tmp.json")


def base(*textos):
    lg.almacen.clear()
    for t in textos:
        lg.agregar_regla(t, guardar=False)
    return lg.construir_tableau()


def formulas(*textos):
    base(*textos)
    letras, _ = lg.asignar_letras()
    return [f for _, f, _ in lg.lineas_reglas()], letras


# ── 1) caso mínimo del video ──
t = base("Si es de día, entonces voy a trabajar",
         "Si llueve, entonces no voy a trabajar",
         "Es de día")
res = t.resumen()
assert [f for _, f, _ in lg.lineas_reglas()] == ["p → q", "r → ¬q", "p"]
assert t.textos == {"p": "es de día", "q": "voy a trabajar", "r": "llueve"}
assert res["n_cerradas"] == 2 and len(res["abiertas"]) == 1 and res["consistente"]
assert t.modelo(res["abiertas"][0]) == ({"p": True, "q": True, "r": False}, [])
print("caso mínimo OK: 2 cerradas, 1 abierta, modelo p=V q=V r=F")

# ── 2) base inconsistente ──
t = base("Si llueve entonces me mojo", "Llueve", "No me mojo")
assert not t.resumen()["consistente"] and not t.resumen()["abiertas"]
print("inconsistente OK")

# ── 3) parser ──
casos = {
    "Llueve y hace frío": "p ∧ q",
    "Llueve o hace frío y no hay sol": "p ∨ (q ∧ ¬r)",
    "Voy a trabajar si y solo si no llueve": "p ↔ ¬q",
    "Si llueve y hace frío entonces me quedo": "p ∧ q → r",
    "No no llueve": "¬¬p",
    "o llueve o nieva": "p ∨ q",
    "Si llueve, entonces si hace frío entonces me quedo": "p → (q → r)",
    "Es de día": "p",
    "es de DÍA y es de dia": "p ∧ p",   # mismo átomo aunque cambien mayúsculas/acentos
}
for texto, esperado in casos.items():
    fs, _ = formulas(texto)
    assert fs[0] == esperado, (texto, fs[0], esperado)
print("parser OK")

# ── 4) tableau vs tabla de verdad (fórmulas al azar) ──
random.seed(7)
ATOMOS = ["a", "b", "c", "d"]


def al_azar(prof):
    if prof == 0 or random.random() < 0.25:
        f = ("atom", random.choice(ATOMOS))
        return ("not", f) if random.random() < 0.3 else f
    op = random.choice(["and", "or", "imp", "iff", "not"])
    if op == "not":
        return ("not", al_azar(prof - 1))
    return (op, al_azar(prof - 1), al_azar(prof - 1))


for _ in range(400):
    fs = [al_azar(3) for _ in range(random.randint(1, 4))]
    lg.almacen.clear()
    for i, f in enumerate(fs, start=1):
        lg.almacen[f"{i:03d}"] = {"texto": "x", "formula": f,
                                 "atomos": [(a, a) for a in ATOMOS if a in str(f)]}
    t = lg.construir_tableau()
    claves = list(t.letras)
    # modelos reales por tabla de verdad
    reales = {c for c in itertools.product([True, False], repeat=len(claves))
              if all(lg.evaluar(f, dict(zip(claves, c))) for f in fs)}
    # modelos que dice el tableau (las letras libres se expanden)
    inv = {v: k for k, v in t.letras.items()}
    vistos = set()
    for h in t.resumen()["abiertas"]:
        vals, libres = t.modelo(h)
        for extra in itertools.product([True, False], repeat=len(libres)):
            todo = {**vals, **dict(zip(libres, extra))}
            vistos.add(tuple(todo[t.letras[c]] for c in claves))
    assert vistos == reales, (fs, vistos, reales)
    assert t.resumen()["consistente"] == bool(reales)
print("tableau == tabla de verdad en 400 bases al azar OK")



# ═══════════════ 3er parcial: encadenamiento y asistente ═══════════════
import encadenamiento as en
import asistente
import voz

VIDEO = ["Si es de día, entonces voy a trabajar", "Si llueve, entonces no voy a trabajar", "Es de día"]


def cargar(*textos):
    lg.almacen.clear()
    for t in textos:
        lg.agregar_regla(t, guardar=False)


# ── 5) hacia adelante ──
cargar(*VIDEO)
r = en.adelante()
assert [(h[0], h[1], h[2]) for h in r.hechos] == [("R3", "p", True)]
assert [(p_.rotulo, p_.premisas, p_.letra, p_.valor) for p_ in r.pasos] == [
    ("R1", [("p", True)], "q", True),
    ("R2", [("q", True)], "r", False)]
assert r.pasos[1].texto == "R2 (r → ¬q) se dispara porque q es V → r = F"
assert r.valores == {"p": True, "q": True, "r": False} and not r.sin_determinar and not r.contradicciones
print("adelante OK: R1 (p→q) y luego R2 (q→r=F)")

cargar("Si llueve entonces me mojo")           # sin hechos: no se dispara nada
r = en.adelante()
assert not r.pasos and r.sin_determinar == [("p", "llueve"), ("q", "me mojo")]
cargar("Si llueve entonces me mojo", "Llueve", "No me mojo")
assert en.adelante().contradicciones            # se detecta la contradicción
cargar("Llueve y hace frío")                    # una regla sin hechos que obliga p y q
assert {p_.letra: p_.valor for p_ in en.adelante().pasos} == {"p": True, "q": True}
print("adelante: sin hechos, contradicción y regla sola OK")

# ── 6) hacia atrás ──
cargar(*VIDEO)
a = en.atras("¿voy a trabajar?")
assert a.estado == "demostrada" and a.prueba.tipo == "regla" and a.prueba.regla.rotulo == "R1"
assert a.prueba.hijos[0].tipo == "hecho" and a.prueba.hijos[0].regla.rotulo == "R3"
a = en.atras("llueve")
assert a.estado == "refutada" and a.prueba.regla.rotulo == "R2"
assert en.atras("no llueve").estado == "demostrada"
assert en.atras("hace frío").estado == "desconocida"
assert en.atras("voy a trabajar y no llueve").estado == "demostrada"
assert en.atras("llueve o voy a trabajar").estado == "demostrada"
cargar("Si llueve entonces me mojo")
a = en.atras("me mojo")
assert a.estado == "indeterminada" and a.motivos
cargar("Voy a la playa si y solo si es fin de semana", "Es fin de semana")
assert en.atras("voy a la playa").estado == "demostrada"      # el ↔ también sirve como regla
print("atrás OK: demostrada / refutada / indeterminada / desconocida")

# ── 7) correctitud contra tabla de verdad (bases al azar) ──
random.seed(11)
comprobadas = 0
for _ in range(300):
    fs = [al_azar(2) for _ in range(random.randint(1, 4))]
    lg.almacen.clear()
    for i, f in enumerate(fs, start=1):
        lg.almacen[f"{i:03d}"] = {"texto": "x", "formula": f,
                                  "atomos": [(c, c) for c in ATOMOS if c in str(f)]}
    claves = list(lg.asignar_letras()[0])
    modelos = [dict(zip(claves, c)) for c in itertools.product([True, False], repeat=len(claves))
               if all(lg.evaluar(f, dict(zip(claves, c))) for f in fs)]
    ad = en.adelante()
    inv = {v: k for k, v in lg.asignar_letras()[0].items()}
    if ad.contradicciones:
        assert not modelos, (fs, ad.contradicciones)    # si dice "contradicción", de verdad no hay modelo
    if modelos:
        for letra, valor in ad.valores.items():          # todo lo que deduce se cumple en todos los modelos
            assert all(m[inv[letra]] == valor for m in modelos), (fs, letra)
        for c in claves:
            res = en.atras(c)
            if res.estado == "demostrada":
                assert all(m[c] for m in modelos), (fs, c)
            elif res.estado == "refutada":
                assert all(not m[c] for m in modelos), (fs, c)
            comprobadas += 1
print(f"correctitud OK (adelante y atrás contra tabla de verdad, {comprobadas} metas)")

# ── 8) asistente (comandos hablados, probados con texto) ──
lg.almacen.clear()
assert asistente.procesar("regla si es de día entonces voy a trabajar").tipo == "regla"
assert asistente.procesar("Regla: Si llueve, entonces no voy a trabajar").tipo == "regla"
r = asistente.procesar("hecho es de día")
assert r.tipo == "hecho" and "R3" in r.texto and "Hecho" in r.voz
assert asistente.procesar("¿Voy a trabajar?").tipo == "pregunta"
assert "Sí, se puede demostrar" in asistente.procesar("pregunta voy a trabajar").voz
assert "lo contrario" in asistente.procesar("puedes demostrar que llueve").voz
assert asistente.procesar("qué se concluye").tipo == "adelante"
assert asistente.procesar("lista las reglas").tipo == "lista"
assert asistente.procesar("borra todas las reglas").tipo == "confirmar_borrado" and len(lg.almacen) == 3
assert asistente.procesar("hecho").ok is False
assert asistente.limpiar_meta("Puedes demostrar que no llueve") == "no llueve"
assert asistente.limpiar_meta("llueve") == "llueve"
assert asistente.procesar("   ").ok is False
print("asistente OK")

# ── 9) voz sin librerías ni micrófono (no debe romper nada) ──
voz_sr, voz_tts = voz.sr, voz.pyttsx3
voz.sr = None
assert voz.estado_microfono()[0] is False
try:
    voz.escuchar()
    raise AssertionError("debió avisar que falta SpeechRecognition")
except voz.ErrorVoz:
    pass
voz.pyttsx3 = None
try:
    voz.hablar("hola")
    raise AssertionError("debió avisar que falta pyttsx3")
except voz.ErrorVoz:
    pass
voz.sr, voz.pyttsx3 = voz_sr, voz_tts
assert voz.para_hablar("p → ¬q ∧ r") == "p entonces no q y r"
print("voz (sin hardware) OK")

lg.RUTA_DATOS.unlink(missing_ok=True)
print("todo bien")
