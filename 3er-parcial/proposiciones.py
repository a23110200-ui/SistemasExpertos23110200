from __future__ import annotations

import json
import re
import unicodedata
from pathlib import Path

VERSION = "v8 (Tableau semántico)"
RUTA_DATOS = Path(__file__).resolve().with_name("proposiciones.json")
MAX_NODOS = 1500  # tope de seguridad para que el árbol no se dispare
ABECEDARIO = "pqrstuvwxyz"

# Fórmulas = tuplas: ("atom", clave) | ("not", f) | ("and"|"or"|"imp"|"iff", f, g)
SIMBOLOS = {"and": "∧", "or": "∨", "imp": "→", "iff": "↔"}
NOMBRES = {
    "and": "Conjunción (∧)",
    "or": "Disyunción (∨)",
    "imp": "Condicional (→)",
    "iff": "Bicondicional (↔)",
    "not": "Negación (¬)",
}
PRECEDENCIA = {"iff": 1, "imp": 2, "or": 3, "and": 4, "not": 5, "atom": 6}

RE_BICOND = re.compile(r"\bsi\s+y\s+s[oó]lo\s+si\b")
RE_ENTONCES = re.compile(r"\bentonces\b")
RE_O = re.compile(r"\bo\b")
RE_Y = re.compile(r"\by\b")
RE_NO = re.compile(r"\bno\b")

almacen: dict[str, dict] = {}  # id → regla


# ───────────────────────── Texto → fórmula ─────────────────────────

def sin_acentos(texto: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", texto) if unicodedata.category(c) != "Mn")


def limpiar_texto(texto: str) -> str:
    t = re.sub(r"[,;:.!¡¿?()\"]", " ", texto.lower())
    return re.sub(r"\s+", " ", t).strip()


def letra_para(indice: int) -> str:
    """p, q, r... y después p1, p2... si se acaban."""
    tope = len(ABECEDARIO)
    return ABECEDARIO[indice] if indice < tope else "p" + str(indice - tope + 1)


def _unir(op: str, partes: list):
    partes = [p for p in partes if p is not None]
    if not partes:
        return None
    f = partes[0]
    for p in partes[1:]:
        f = (op, f, p)
    return f


def _atomo(fragmento: str, ctx: dict):
    frag = fragmento.strip()
    cantidad = len(RE_NO.findall(frag))
    limpia = re.sub(r"\s+", " ", RE_NO.sub(" ", frag)).strip()
    if limpia == "":
        ctx["adv"].append("Hay un conector sin proposición a un lado; se ignoró.")
        return None
    clave = sin_acentos(limpia)  # misma idea escrita igual = mismo átomo
    ctx["atomos"].setdefault(clave, limpia)
    f = ("atom", clave)
    for _ in range(cantidad):  # cada «no» agrega una negación
        f = ("not", f)
    return f


def _conj(texto: str, ctx: dict):
    return _unir("and", [_atomo(p, ctx) for p in RE_Y.split(texto)])


def _disy(texto: str, ctx: dict):
    texto = texto.strip()
    if re.match(r"o\b", texto):  # «o A o B»: se ignora el primer «o»
        texto = texto.removeprefix("o").strip()
    return _unir("or", [_conj(p, ctx) for p in RE_O.split(texto)])


def _cond(texto: str, ctx: dict):
    texto = texto.strip()
    inicia_si = re.match(r"si\b", texto) is not None
    if inicia_si:
        texto = texto.removeprefix("si").strip()
    m = RE_ENTONCES.search(texto)
    if m:
        ant, cons = texto[:m.start()], texto[m.end():]
        if not ant.strip():
            ctx["adv"].append("Falta el antecedente antes de «entonces»; se ignoró.")
            return _cond(cons, ctx)
        izq = _disy(ant, ctx)
        der = _cond(cons, ctx)
        if izq is None or der is None:
            ctx["adv"].append("Falta una parte del condicional.")
            return izq if izq is not None else der
        return ("imp", izq, der)
    if inicia_si:
        ctx["adv"].append("«si» sin «entonces»; se tomó como proposición simple.")
    return _disy(texto, ctx)


def _bicond(texto: str, ctx: dict):
    partes = RE_BICOND.split(texto)
    fs = [_cond(p, ctx) for p in partes if p.strip()]
    if len(fs) < len(partes):
        ctx["adv"].append("Falta una parte del «si y solo si».")
    return _unir("iff", fs)


def analizar(texto: str) -> dict:
    ctx = {"atomos": {}, "adv": []}
    formula = _bicond(limpiar_texto(texto), ctx)
    return {
        "formula": formula,
        "atomos": list(ctx["atomos"].items()),  # (clave, texto) en orden de aparición
        "advertencias": ctx["adv"],
        "conectivos": conectivos_usados(formula) if formula else [],
    }


def conectivos_usados(f) -> list[str]:
    usados: list[str] = []
    pendientes = [f]
    while pendientes:
        g = pendientes.pop(0)
        if g[0] == "atom":
            continue
        if NOMBRES[g[0]] not in usados:
            usados.append(NOMBRES[g[0]])
        pendientes.extend(g[1:])
    return usados


# ───────────────────────── Fórmula → texto ─────────────────────────

def formatear(f, letras: dict | None = None) -> str:
    tipo = f[0]
    if tipo == "atom":
        return letras.get(f[1], f[1]) if letras else f[1]
    if tipo == "not":
        s = formatear(f[1], letras)
        return "¬" + (s if f[1][0] in ("atom", "not") else f"({s})")

    p = PRECEDENCIA[tipo]

    def lado(h, derecho: bool) -> str:
        s = formatear(h, letras)
        q = PRECEDENCIA[h[0]]
        mixto = tipo in ("and", "or") and h[0] in ("and", "or") and h[0] != tipo
        igual_sin_parentesis = q == p and tipo in ("and", "or") and not derecho
        if mixto or q < p or (q == p and not igual_sin_parentesis):
            return f"({s})"
        return s

    return f"{lado(f[1], False)} {SIMBOLOS[tipo]} {lado(f[2], True)}"


def evaluar(f, asignacion: dict) -> bool:
    t = f[0]
    if t == "atom":
        return asignacion[f[1]]
    if t == "not":
        return not evaluar(f[1], asignacion)
    x, y = evaluar(f[1], asignacion), evaluar(f[2], asignacion)
    if t == "and":
        return x and y
    if t == "or":
        return x or y
    if t == "imp":
        return (not x) or y
    return x == y


# ───────────────────────── Base de reglas ─────────────────────────

def asignar_letras(ids: list[str] | None = None) -> tuple[dict[str, str], dict[str, str]]:
    """clave → letra y letra → frase, en orden de aparición entre las reglas elegidas."""
    elegidas = list(almacen) if ids is None else [i for i in ids if i in almacen]
    por_clave: dict[str, str] = {}
    por_letra: dict[str, str] = {}
    for i in elegidas:
        for clave, frase in almacen[i]["atomos"]:
            if clave in por_clave:
                continue
            letra = letra_para(len(por_clave))
            por_clave[clave] = letra
            por_letra[letra] = frase
    return por_clave, por_letra


def rotulo(id_regla: str) -> str:
    return "R" + str(int(id_regla))


def lineas_reglas(ids: list[str] | None = None) -> list[tuple[str, str, str]]:
    """(rótulo, fórmula, texto escrito) de cada regla."""
    elegidas = list(almacen) if ids is None else [i for i in ids if i in almacen]
    letras, _ = asignar_letras(elegidas)
    return [(rotulo(i), formatear(almacen[i]["formula"], letras), almacen[i]["texto"])
            for i in elegidas]


def _clave_id(n: int) -> str:
    return str(n).zfill(3)


def _renumerar() -> None:
    """Deja los ids consecutivos (001, 002...) después de borrar."""
    en_orden = [almacen[k] for k in sorted(almacen, key=int)]
    almacen.clear()
    almacen.update({_clave_id(n): regla for n, regla in enumerate(en_orden, start=1)})


def agregar_regla(texto: str, guardar: bool = True) -> dict | None:
    analisis = analizar(texto)
    if analisis["formula"] is None:
        return None
    nuevo = _clave_id(len(almacen) + 1)  # los ids siempre son consecutivos
    almacen[nuevo] = {
        "texto": texto.strip(),
        "formula": analisis["formula"],
        "atomos": analisis["atomos"],
        "conectivos": analisis["conectivos"],
    }
    if guardar:
        volcar_a_disco()
    return {"id": nuevo, "texto": texto.strip(), "analisis": analisis}


def quitar_regla(id_regla: str) -> tuple[bool, str]:
    if id_regla not in almacen:
        return False, "No existe esa regla."
    almacen.pop(id_regla)
    _renumerar()
    return volcar_a_disco()


def vaciar_reglas() -> tuple[bool, str]:
    almacen.clear()
    return volcar_a_disco()


def volcar_a_disco() -> tuple[bool, str]:
    por_clave, por_letra = asignar_letras()
    contenido = {
        "version": 2,
        "atomos": por_letra,
        "reglas": {k: {"original": r["texto"], "formula": formatear(r["formula"], por_clave)}
                   for k, r in almacen.items()},
    }
    tmp = RUTA_DATOS.with_suffix(".tmp")  # se escribe aparte y luego se cambia, por si truena a medias
    try:
        tmp.write_text(json.dumps(contenido, ensure_ascii=False, indent=2), encoding="utf-8")
        tmp.replace(RUTA_DATOS)
    except OSError as fallo:
        return False, str(fallo)
    return (True, "")


def leer_de_disco() -> tuple[bool, str]:
    almacen.clear()
    if not RUTA_DATOS.is_file():
        return (True, "")
    try:
        crudo = json.loads(RUTA_DATOS.read_text(encoding="utf-8"))
        # solo importa el texto escrito: la fórmula se arma de nuevo (así sirven también los JSON viejos)
        for k in sorted(crudo["reglas"], key=int):
            agregar_regla(str(crudo["reglas"][k]["original"]), guardar=False)
    except Exception as fallo:
        return False, f"No se pudo leer el JSON: {fallo}"
    return (True, "")


# ───────────────────────── Tableau semántico ─────────────────────────

def neg(f):
    return ("not", f)


def descomponer(f):
    """(tipo, partes, nombre) o None si f ya es una letra o letra negada.
    alfa: partes = fórmulas que van en cadena en la misma rama.
    beta: partes = lista de ramas (cada rama es una cadena de fórmulas)."""
    t = f[0]
    if t == "and":
        return "alfa", [f[1], f[2]], "∧"
    if t == "or":
        return "beta", [[f[1]], [f[2]]], "∨"
    if t == "imp":
        return "beta", [[neg(f[1])], [f[2]]], "→"
    if t == "iff":
        return "beta", [[f[1], f[2]], [neg(f[1]), neg(f[2])]], "↔"
    if t == "not":
        g = f[1]
        u = g[0]
        if u == "not":
            return "alfa", [g[1]], "¬¬"
        if u == "or":
            return "alfa", [neg(g[1]), neg(g[2])], "¬∨"
        if u == "imp":
            return "alfa", [g[1], neg(g[2])], "¬→"
        if u == "and":
            return "beta", [[neg(g[1])], [neg(g[2])]], "¬∧"
        if u == "iff":
            return "beta", [[g[1], neg(g[2])], [neg(g[1]), g[2]]], "¬↔"
    return None


class Nodo:
    __slots__ = ("id", "formula", "padre", "hijos", "paso", "rotulo",
                 "aplicado", "regla", "cierre", "conflicto", "muerto")

    def __init__(self, id_, formula, padre, paso, rotulo=None):
        self.id = id_
        self.formula = formula
        self.padre = padre
        self.hijos = []
        self.paso = paso          # paso en el que apareció (0 = reglas iniciales)
        self.rotulo = rotulo      # "R1", "R2"... solo en las reglas iniciales
        self.aplicado = None      # paso en el que se desarrolló (✓)
        self.regla = None         # regla de expansión usada (∧, →, ¬∨...)
        self.cierre = None        # paso en que la rama se cerró (solo hojas)
        self.conflicto = None     # clave del átomo que se contradice
        self.muerto = False       # ya no tiene ramas abiertas debajo


class Tableau:
    def __init__(self, formulas: list[tuple[str, tuple]], letras: dict, textos: dict):
        self.letras = letras      # clave → letra
        self.textos = textos      # letra → significado
        self.nodos: list[Nodo] = []
        self.raiz: Nodo | None = None
        self.pasos: list[tuple[int, Nodo, str]] = []
        self.total_pasos = 0
        self.truncado = False

        ultimo = None
        for rot, f in formulas:
            ultimo = self._nuevo(f, ultimo, 0, rot)
            if self.raiz is None:
                self.raiz = ultimo
        if ultimo is not None:
            self._revisar_cierre(ultimo, 0)
            self._expandir_todo()

    # --- construcción ---
    def _nuevo(self, formula, padre, paso, rotulo=None) -> Nodo:
        n = Nodo(len(self.nodos), formula, padre, paso, rotulo)
        self.nodos.append(n)
        if padre is not None:
            padre.hijos.append(n)
        return n

    def _cadena(self, padre: Nodo, formulas: list, paso: int) -> Nodo:
        for f in formulas:
            padre = self._nuevo(f, padre, paso)
        return padre

    def _revisar_cierre(self, hoja: Nodo, paso: int) -> bool:
        """Cierra la rama si tiene un átomo y su negación."""
        pos, negs = {}, set()
        n = hoja
        while n is not None:
            f = n.formula
            if f[0] == "atom":
                pos.setdefault(f[1], n)
            elif f[0] == "not" and f[1][0] == "atom":
                negs.add(f[1][1])
            n = n.padre
        for clave in pos:
            if clave in negs:
                hoja.cierre = paso
                hoja.conflicto = clave
                return True
        return False

    def _hojas_abiertas_bajo(self, nodo: Nodo) -> list[Nodo]:
        res, pila = [], [nodo]
        while pila:
            x = pila.pop()
            if x.hijos:
                pila.extend(reversed(x.hijos))
            elif x.cierre is None:
                res.append(x)
        return res

    def _tiene_abierta(self, nodo: Nodo) -> bool:
        if nodo.muerto:
            return False
        pila = [nodo]
        while pila:
            x = pila.pop()
            if x.hijos:
                pila.extend(x.hijos)
            elif x.cierre is None:
                return True
        nodo.muerto = True
        return False

    def _elegir(self) -> Nodo | None:
        """Primero las reglas sin ramificar (alfa), luego las que ramifican (beta), en orden."""
        primera_beta = None
        for n in self.nodos:
            if n.aplicado is not None or n.muerto:
                continue
            d = descomponer(n.formula)
            if d is None or not self._tiene_abierta(n):
                continue
            if d[0] == "alfa":
                return n
            if primera_beta is None:
                primera_beta = n
        return primera_beta

    def _expandir_todo(self) -> None:
        paso = 0
        while True:
            if len(self.nodos) > MAX_NODOS:
                self.truncado = True
                break
            n = self._elegir()
            if n is None:
                break
            paso += 1
            tipo, partes, nombre = descomponer(n.formula)
            for hoja in self._hojas_abiertas_bajo(n):
                ramas = [partes] if tipo == "alfa" else partes
                for rama in ramas:
                    self._revisar_cierre(self._cadena(hoja, rama, paso), paso)
            n.aplicado = paso
            n.regla = nombre
            self.pasos.append((paso, n, nombre))
        self.total_pasos = paso

    # --- consulta ---
    def texto(self, nodo: Nodo) -> str:
        return formatear(nodo.formula, self.letras)

    def hojas(self) -> list[Nodo]:
        res, pila = [], [self.raiz] if self.raiz else []
        while pila:
            x = pila.pop()
            if x.hijos:
                pila.extend(reversed(x.hijos))
            else:
                res.append(x)
        return res

    def modelo(self, hoja: Nodo) -> tuple[dict[str, bool], list[str]]:
        """Asignación de la rama: {letra: valor} y letras que quedan libres."""
        vals = {}
        n = hoja
        while n is not None:
            f = n.formula
            if f[0] == "atom":
                vals[self.letras[f[1]]] = True
            elif f[0] == "not" and f[1][0] == "atom":
                vals[self.letras[f[1][1]]] = False
            n = n.padre
        ordenado = {l: vals[l] for l in self.textos if l in vals}
        libres = [l for l in self.textos if l not in vals]
        return ordenado, libres

    def resumen(self) -> dict:
        hojas = self.hojas()
        abiertas = [h for h in hojas if h.cierre is None]
        return {
            "abiertas": abiertas,
            "n_cerradas": len(hojas) - len(abiertas),
            "consistente": bool(abiertas),
        }


def construir_tableau(ids: list[str] | None = None) -> Tableau | None:
    elegidas = list(almacen) if ids is None else [i for i in ids if i in almacen]
    if not elegidas:
        return None
    letras, frases = asignar_letras(elegidas)
    return Tableau([(rotulo(i), almacen[i]["formula"]) for i in elegidas], letras, frases)
