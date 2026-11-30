from __future__ import annotations

import json
import os
import re
import unicodedata
from pathlib import Path

VERSION = "v8 (Tableau semántico)"
ARCHIVO_JSON = Path(__file__).resolve().parent / "proposiciones.json"
MAX_NODOS = 1500  # tope de seguridad para que el árbol no se dispare
LETRAS = "pqrstuvwxyz"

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

reglas: dict[str, dict] = {}


# ───────────────────────── Texto → fórmula ─────────────────────────

def sin_acentos(texto: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", texto) if unicodedata.category(c) != "Mn")


def normalizar(texto: str) -> str:
    t = re.sub(r"[,;:.!¡¿?()\"]", " ", texto.lower())
    return re.sub(r"\s+", " ", t).strip()


def nombre_letra(n: int) -> str:
    return LETRAS[n] if n < len(LETRAS) else f"p{n - len(LETRAS) + 1}"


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
    if not limpia:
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
        texto = texto[1:].strip()
    return _unir("or", [_conj(p, ctx) for p in RE_O.split(texto)])


def _cond(texto: str, ctx: dict):
    texto = texto.strip()
    inicia_si = re.match(r"si\b", texto) is not None
    if inicia_si:
        texto = texto[2:].strip()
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


def interpretar(texto: str) -> dict:
    ctx = {"atomos": {}, "adv": []}
    formula = _bicond(normalizar(texto), ctx)
    return {
        "formula": formula,
        "atomos": list(ctx["atomos"].items()),  # (clave, texto) en orden de aparición
        "advertencias": ctx["adv"],
        "tipos": conectivos_usados(formula) if formula else [],
    }


def conectivos_usados(f) -> list[str]:
    vistos = []

    def rec(g):
        if g[0] == "atom":
            return
        if NOMBRES[g[0]] not in vistos:
            vistos.append(NOMBRES[g[0]])
        for h in g[1:]:
            rec(h)

    rec(f)
    return vistos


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

def mapeo_global(ids: list[str] | None = None) -> tuple[dict[str, str], dict[str, str]]:
    """clave → letra y letra → texto, en orden de aparición entre las reglas."""
    if ids is None:
        ids = list(reglas)
    clave_a_letra, letra_a_texto = {}, {}
    for id_r in ids:
        if id_r not in reglas:
            continue
        for clave, texto in reglas[id_r]["atomos"]:
            if clave not in clave_a_letra:
                letra = nombre_letra(len(clave_a_letra))
                clave_a_letra[clave] = letra
                letra_a_texto[letra] = texto
    return clave_a_letra, letra_a_texto


def rotulo(id_regla: str) -> str:
    return f"R{int(id_regla)}"


def lineas_reglas(ids: list[str] | None = None) -> list[tuple[str, str, str]]:
    """(rótulo, fórmula, texto original) de cada regla."""
    if ids is None:
        ids = list(reglas)
    letras, _ = mapeo_global(ids)
    return [(rotulo(i), formatear(reglas[i]["formula"], letras), reglas[i]["original"])
            for i in ids if i in reglas]


def _renumerar() -> None:
    nuevas = {f"{n:03d}": r for n, (_, r) in enumerate(sorted(reglas.items(), key=lambda kv: int(kv[0])), start=1)}
    reglas.clear()
    reglas.update(nuevas)


def registrar_texto(texto: str, guardar: bool = True) -> dict | None:
    analisis = interpretar(texto)
    if analisis["formula"] is None:
        return None
    id_regla = f"{max((int(k) for k in reglas), default=0) + 1:03d}"
    reglas[id_regla] = {
        "original": texto.strip(),
        "formula": analisis["formula"],
        "atomos": analisis["atomos"],
        "tipos": analisis["tipos"],
    }
    if guardar:
        guardar_json()
    return {"id": id_regla, "original": texto.strip(), "analisis": analisis}


def eliminar_regla(id_regla: str) -> tuple[bool, str]:
    if id_regla not in reglas:
        return False, "La regla no existe."
    del reglas[id_regla]
    _renumerar()
    return guardar_json()


def eliminar_todas() -> tuple[bool, str]:
    reglas.clear()
    return guardar_json()


def guardar_json() -> tuple[bool, str]:
    letras, textos = mapeo_global()
    datos = {
        "version": 2,
        "atomos": textos,
        "reglas": {i: {"original": r["original"], "formula": formatear(r["formula"], letras)}
                   for i, r in reglas.items()},
    }
    temporal = ARCHIVO_JSON.with_name(ARCHIVO_JSON.name + ".tmp")
    try:
        with open(temporal, "w", encoding="utf-8") as f:
            json.dump(datos, f, ensure_ascii=False, indent=2)
        os.replace(temporal, ARCHIVO_JSON)
        return True, ""
    except OSError as error:
        return False, str(error)


def cargar_json() -> tuple[bool, str]:
    reglas.clear()
    if not ARCHIVO_JSON.exists():
        return True, ""
    try:
        with open(ARCHIVO_JSON, encoding="utf-8") as f:
            datos = json.load(f)
        # solo se lee "original": la fórmula se vuelve a armar (así sirve con JSON viejos)
        for id_regla in sorted(datos["reglas"], key=int):
            registrar_texto(str(datos["reglas"][id_regla]["original"]), guardar=False)
    except Exception as error:
        return False, f"Error al cargar JSON: {error}"
    return True, ""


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
    if ids is None:
        ids = list(reglas)
    ids = [i for i in ids if i in reglas]
    if not ids:
        return None
    letras, textos = mapeo_global(ids)
    return Tableau([(rotulo(i), reglas[i]["formula"]) for i in ids], letras, textos)
