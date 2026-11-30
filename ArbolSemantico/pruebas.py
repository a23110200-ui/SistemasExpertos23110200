"""Pruebas rápidas del motor lógico. Se corre con:  python pruebas.py"""
import itertools
import random

import proposiciones as lg

# que las pruebas no toquen proposiciones.json
lg.ARCHIVO_JSON = lg.ARCHIVO_JSON.with_name("_pruebas_tmp.json")


def base(*textos):
    lg.reglas.clear()
    for t in textos:
        lg.registrar_texto(t, guardar=False)
    return lg.construir_tableau()


def formulas(*textos):
    base(*textos)
    letras, _ = lg.mapeo_global()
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
    lg.reglas.clear()
    for i, f in enumerate(fs, start=1):
        lg.reglas[f"{i:03d}"] = {"original": "x", "formula": f,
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

lg.ARCHIVO_JSON.unlink(missing_ok=True)
print("todo bien")
