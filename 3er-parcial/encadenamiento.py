"""Encadenamiento hacia adelante y hacia atrás sobre la base de reglas.

Las reglas son fórmulas cualquiera (no solo "si p entonces q"), así que no se compara
texto: para decidir qué fuerza una regla se revisan sus valores posibles (cada regla
tiene pocos átomos, por eso es barato).

  - Un HECHO es una regla que ya es una letra o una letra negada (p, ¬q).
  - Adelante: se parte de los hechos y se dispara cada regla que obliga a que algún
    átomo tome un valor. Se guarda el orden y las premisas de cada disparo.
  - Atrás: dada una meta, se buscan reglas que la garanticen y sus premisas pasan a
    ser submetas, hasta llegar a hechos.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from itertools import combinations, product

import proposiciones as logica

MAX_ATOMOS_REGLA = 8   # una regla con más átomos se salta (el cálculo crece como 3^n)
MAX_PROFUNDIDAD = 20   # tope de submetas encadenadas


# ───────────────────────── utilidades de fórmulas ─────────────────────────

def atomos_de(f) -> list[str]:
    """Claves de los átomos de f, sin repetir, en orden de aparición."""
    if f[0] == "atom":
        return [f[1]]
    salida: list[str] = []
    for hijo in f[1:]:
        for a in atomos_de(hijo):
            if a not in salida:
                salida.append(a)
    return salida


def literal_de(f):
    """(clave, valor) si f es p o ¬p; si no, None."""
    if f[0] == "atom":
        return f[1], True
    if f[0] == "not" and f[1][0] == "atom":
        return f[1][1], False
    return None


def _completaciones(f, parcial: dict):
    """Asignaciones completas que respetan 'parcial' y hacen verdadera a f."""
    libres = [a for a in atomos_de(f) if a not in parcial]
    for combo in product((True, False), repeat=len(libres)):
        asignacion = {**parcial, **dict(zip(libres, combo))}
        if logica.evaluar(f, asignacion):
            yield asignacion


def _forzados(f, parcial: dict):
    """Átomos libres que toman siempre el mismo valor si f es verdadera.
    None si f ya no se puede cumplir con 'parcial'."""
    sats = list(_completaciones(f, parcial))
    if not sats:
        return None
    libres = [a for a in atomos_de(f) if a not in parcial]
    return {a: sats[0][a] for a in libres if all(s[a] == sats[0][a] for s in sats)}


def _fuerza(f, parcial: dict, atomo: str, valor: bool) -> bool:
    """¿Con 'parcial', f obliga a que atomo = valor? (y f sigue siendo posible)"""
    hubo = False
    for asignacion in _completaciones(f, parcial):
        hubo = True
        if asignacion[atomo] != valor:
            return False
    return hubo


def _premisas_minimas(f, parcial: dict, atomo: str, valor: bool) -> dict:
    """Quita premisas mientras la regla siga forzando lo mismo."""
    quedan = dict(parcial)
    for clave in reversed(list(parcial)):
        prueba = {k: v for k, v in quedan.items() if k != clave}
        if _fuerza(f, prueba, atomo, valor):
            quedan = prueba
    return quedan


def _vf(valor: bool) -> str:
    return "V" if valor else "F"


# ───────────────────────── base de trabajo ─────────────────────────

@dataclass
class Regla:
    rotulo: str
    formula: tuple
    atomos: list
    literal: tuple | None   # (clave, valor) si es un hecho
    texto: str              # fórmula con letras, ej. "p → q"


class Base:
    """Reglas elegidas, con letras asignadas y los hechos ya separados."""

    def __init__(self, ids: list[str] | None = None):
        elegidas = list(logica.almacen) if ids is None else [i for i in ids if i in logica.almacen]
        self.letras, self.frases = logica.asignar_letras(elegidas)
        self.reglas: list[Regla] = []
        self.hechos: dict[str, tuple[bool, Regla]] = {}
        self.conflictos: list[str] = []
        self.avisos: list[str] = []

        for i in elegidas:
            f = logica.almacen[i]["formula"]
            r = Regla(logica.rotulo(i), f, atomos_de(f), literal_de(f), logica.formatear(f, self.letras))
            if r.literal is None and len(r.atomos) > MAX_ATOMOS_REGLA:
                self.avisos.append(f"{r.rotulo} tiene más de {MAX_ATOMOS_REGLA} átomos y no se usó.")
                continue
            self.reglas.append(r)
            if r.literal is not None:
                clave, valor = r.literal
                previo = self.hechos.get(clave)
                if previo is None:
                    self.hechos[clave] = (valor, r)
                elif previo[0] != valor:
                    self.conflictos.append(f"El hecho {r.rotulo} ({r.texto}) contradice al hecho {previo[1].rotulo} ({previo[1].texto}).")

    def letra(self, clave: str) -> str:
        return self.letras.get(clave, clave)

    def frase(self, clave: str) -> str:
        return self.frases.get(self.letra(clave), clave)

    def lit(self, clave: str, valor: bool) -> str:
        return f"{self.letra(clave)} = {_vf(valor)}"

    def frase_lit(self, clave: str, valor: bool) -> str:
        return self.frase(clave) if valor else "no " + self.frase(clave)

    def no_hechos(self) -> list[Regla]:
        return [r for r in self.reglas if r.literal is None]


# ───────────────────────── hacia adelante ─────────────────────────

@dataclass
class PasoAdelante:
    num: int
    rotulo: str
    formula: str
    premisas: list          # [(letra, valor)]
    letra: str
    valor: bool
    texto: str              # "R2 (r → ¬q) se dispara porque q es V → r = F"
    significado: str        # lo mismo, con las frases del usuario


@dataclass
class ResultadoAdelante:
    hechos: list = field(default_factory=list)            # [(rótulo, letra, valor, frase)]
    pasos: list = field(default_factory=list)
    valores: dict = field(default_factory=dict)           # letra → bool
    sin_determinar: list = field(default_factory=list)    # [(letra, frase)]
    contradicciones: list = field(default_factory=list)
    avisos: list = field(default_factory=list)

    def lineas(self) -> list[tuple[str, str]]:
        """Texto listo para mostrar: (renglón, etiqueta de color)."""
        sal: list[tuple[str, str]] = []
        sal.append(("Hechos de partida\n", "titulo"))
        if not self.hechos:
            sal.append(("  (no hay hechos: ninguna regla es una letra sola)\n", "tenue"))
        for rot, letra, valor, frase in self.hechos:
            sal.append((f"  {rot}: {letra} = {_vf(valor)}   ({frase}{'' if valor else ' → falso'})\n", ""))

        sal.append(("\nOrden en que se disparan las reglas\n", "titulo"))
        if not self.pasos:
            sal.append(("  No se dispara ninguna regla: con estos hechos no se puede concluir nada nuevo.\n", "tenue"))
        for p in self.pasos:
            sal.append((f"  {p.num}. {p.texto}\n", "paso"))
            sal.append((f"       {p.significado}\n", "tenue"))

        sal.append(("\nLo que se concluye\n", "titulo"))
        for letra, valor in self.valores.items():
            sal.append((f"  {letra} = {_vf(valor)}\n", "ok" if valor else "mal"))
        if self.sin_determinar:
            sal.append(("\nNo se puede determinar\n", "titulo"))
            for letra, frase in self.sin_determinar:
                sal.append((f"  {letra}   ({frase})\n", "tenue"))

        if self.contradicciones or self.avisos:
            sal.append(("\nAvisos\n", "titulo"))
            for c in self.contradicciones:
                sal.append((f"  ✕ {c}\n", "mal"))
            for a in self.avisos:
                sal.append((f"  · {a}\n", "tenue"))
        return sal

    def hablado(self) -> str:
        partes = []
        if self.contradicciones:
            partes.append("Encontré una contradicción. " + " ".join(self.contradicciones))
        if not self.pasos:
            partes.append("No se dispara ninguna regla, así que no puedo concluir nada nuevo.")
        else:
            partes.append(f"Se dispararon {len(self.pasos)} reglas.")
            for p in self.pasos:
                partes.append(p.significado.replace("→", "entonces").replace("=", "es").rstrip(".") + ".")
        if self.sin_determinar:
            partes.append("No puedo determinar: " + ", ".join(f for _, f in self.sin_determinar) + ".")
        return " ".join(partes)


def adelante(ids: list[str] | None = None) -> ResultadoAdelante:
    b = Base(ids)
    res = ResultadoAdelante(avisos=list(b.avisos), contradicciones=list(b.conflictos))
    valores: dict[str, bool] = {}

    for r in b.reglas:  # 1) los hechos
        if r.literal is None:
            continue
        clave, valor = r.literal
        if clave not in valores:
            valores[clave] = valor
            res.hechos.append((r.rotulo, b.letra(clave), valor, b.frase(clave)))

    avisadas: set[str] = set()
    hubo_cambio = True
    while hubo_cambio:  # 2) se repasan las reglas hasta que ya no salga nada nuevo
        hubo_cambio = False
        for r in b.no_hechos():
            parcial = {a: valores[a] for a in r.atomos if a in valores}
            forzado = _forzados(r.formula, parcial)
            if forzado is None:
                if r.rotulo not in avisadas:
                    avisadas.add(r.rotulo)
                    conocidos = ", ".join(b.lit(k, v) for k, v in parcial.items())
                    res.contradicciones.append(f"{r.rotulo} ({r.texto}) no se puede cumplir con lo ya conocido ({conocidos}).")
                continue
            for clave in r.atomos:
                if clave in valores or clave not in forzado:
                    continue
                valor = forzado[clave]
                prem = _premisas_minimas(r.formula, parcial, clave, valor)
                premisas = [(b.letra(a), prem[a]) for a in r.atomos if a in prem]
                porque = " y ".join(f"{l} es {_vf(v)}" for l, v in premisas)
                cuerpo = f"se dispara porque {porque}" if premisas else "se dispara sin necesitar premisas"
                texto = f"{r.rotulo} ({r.texto}) {cuerpo} → {b.letra(clave)} = {_vf(valor)}"
                sig = " y ".join(b.frase_lit(a, prem[a]) for a in r.atomos if a in prem)
                significado = (f"{sig} → {b.frase_lit(clave, valor)}" if sig
                               else f"{b.frase_lit(clave, valor)} (lo garantiza la regla por sí sola)")
                res.pasos.append(PasoAdelante(len(res.pasos) + 1, r.rotulo, r.texto, premisas,
                                              b.letra(clave), valor, texto, significado))
                valores[clave] = valor
                hubo_cambio = True

    res.valores = {b.letra(k): v for k, v in valores.items()}
    res.sin_determinar = [(l, b.frases[l]) for l in b.frases if l not in res.valores]
    return res


# ───────────────────────── hacia atrás ─────────────────────────

@dataclass
class NodoPrueba:
    tipo: str                       # "hecho" | "regla" | "y" | "o"
    clave: str | None = None
    valor: bool | None = None
    regla: Regla | None = None
    hijos: list = field(default_factory=list)


def _nnf(f, positivo: bool = True):
    """Meta en forma de ('lit', clave, valor) / ('y', [..]) / ('o', [..])."""
    t = f[0]
    if t == "atom":
        return ("lit", f[1], positivo)
    if t == "not":
        return _nnf(f[1], not positivo)
    a, c = f[1], f[2]
    if t == "and":
        return ("y" if positivo else "o", [_nnf(a, positivo), _nnf(c, positivo)])
    if t == "or":
        return ("o" if positivo else "y", [_nnf(a, positivo), _nnf(c, positivo)])
    if t == "imp":  # a → c  ≡  ¬a ∨ c
        if positivo:
            return ("o", [_nnf(a, False), _nnf(c, True)])
        return ("y", [_nnf(a, True), _nnf(c, False)])
    # iff
    if positivo:
        return ("o", [("y", [_nnf(a, True), _nnf(c, True)]), ("y", [_nnf(a, False), _nnf(c, False)])])
    return ("o", [("y", [_nnf(a, True), _nnf(c, False)]), ("y", [_nnf(a, False), _nnf(c, True)])])


class _Probador:
    def __init__(self, base: Base):
        self.b = base
        self.cache: dict = {}
        self.registro: list[str] = []   # por qué falló (para explicar)

    def premisas(self, r: Regla, clave: str, valor: bool) -> list[dict]:
        """Conjuntos mínimos de premisas con los que la regla r garantiza clave = valor."""
        llave = (r.rotulo, clave, valor)
        if llave in self.cache:
            return self.cache[llave]
        otros = [a for a in r.atomos if a != clave]
        halladas: list[dict] = []
        for tam in range(len(otros) + 1):
            for sub in combinations(otros, tam):
                for signos in product((True, False), repeat=tam):
                    p = dict(zip(sub, signos))
                    if any(all(p.get(k) == v for k, v in h.items()) for h in halladas):
                        continue  # ya hay uno más corto contenido en este
                    if _fuerza(r.formula, p, clave, valor):
                        halladas.append(p)
        self.cache[llave] = halladas
        return halladas

    def literal(self, clave: str, valor: bool, pila: tuple, prof: int):
        if (clave, valor) in pila or prof > MAX_PROFUNDIDAD:
            return None
        hecho = self.b.hechos.get(clave)
        if hecho is not None and hecho[0] == valor:
            return NodoPrueba("hecho", clave, valor, hecho[1])
        hubo_regla = False
        for r in self.b.no_hechos():
            if clave not in r.atomos:
                continue
            for p in self.premisas(r, clave, valor):
                hubo_regla = True
                hijos = []
                for k, v in p.items():
                    sub = self.literal(k, v, pila + ((clave, valor),), prof + 1)
                    if sub is None:
                        self.registro.append(f"{r.rotulo} ({r.texto}) necesitaría {self.b.lit(k, v)}, pero eso no se puede demostrar.")
                        break
                    hijos.append(sub)
                else:
                    return NodoPrueba("regla", clave, valor, r, hijos)
        if not hubo_regla:
            self.registro.append(f"Ninguna regla ni hecho permite concluir {self.b.lit(clave, valor)}.")
        return None

    def demostrar(self, n):
        if n[0] == "lit":
            return self.literal(n[1], n[2], (), 0)
        if n[0] == "y":
            hijos = []
            for sub in n[1]:
                h = self.demostrar(sub)
                if h is None:
                    return None
                hijos.append(h)
            return NodoPrueba("y", hijos=hijos)
        for sub in n[1]:  # "o": basta una alternativa
            h = self.demostrar(sub)
            if h is not None:
                return NodoPrueba("o", hijos=[h])
        return None


@dataclass
class ResultadoAtras:
    meta: str                       # lo que escribió el usuario
    formula: str = ""               # la meta con letras
    estado: str = "error"           # demostrada | refutada | indeterminada | desconocida | error
    prueba: NodoPrueba | None = None
    base: Base | None = None
    motivos: list = field(default_factory=list)
    mensaje: str = ""

    # --- texto para pantalla ---
    def lineas(self) -> list[tuple[str, str]]:
        sal: list[tuple[str, str]] = [(f"Meta: {self.meta.strip()}", "titulo")]
        if self.formula:
            sal[-1] = (f"Meta: {self.meta.strip()}   →   {self.formula}\n", "titulo")
        else:
            sal[-1] = (sal[-1][0] + "\n", "titulo")
        if self.estado == "demostrada":
            sal.append(("✔ SE PUEDE DEMOSTRAR\n", "ok"))
        elif self.estado == "refutada":
            sal.append(("✘ NO se puede demostrar, pero SÍ se demuestra lo contrario\n", "mal"))
        elif self.estado == "indeterminada":
            sal.append(("? No se puede demostrar ni la meta ni su negación con estas reglas\n", "mal"))
        else:
            sal.append((self.mensaje + "\n", "mal"))
            return sal

        if self.prueba is not None:
            sal.append(("\nCadena de demostración\n", "titulo"))
            sal += _lineas_prueba(self.prueba, self.base, 0)
        else:
            sal.append(("\nPor qué no se pudo\n", "titulo"))
            for m in self.motivos[:8]:
                sal.append((f"  · {m}\n", "tenue"))
        return sal

    # --- texto para la voz ---
    def hablado(self) -> str:
        if self.estado in ("desconocida", "error"):
            return self.mensaje
        if self.estado == "indeterminada":
            return "No puedo demostrar ni eso ni lo contrario con las reglas que tengo."
        cuerpo = _hablar_nodo(self.prueba, self.base)
        if self.estado == "demostrada":
            return f"Sí, se puede demostrar. {cuerpo}."
        return f"No se puede demostrar, pero sí se demuestra lo contrario. {cuerpo}."


def _lineas_prueba(n: NodoPrueba, b: Base, nivel: int) -> list[tuple[str, str]]:
    sangria = "    " * nivel
    flecha = "└─ " if nivel else ""
    if n.tipo in ("y", "o"):
        sal: list[tuple[str, str]] = []
        if n.tipo == "y" and len(n.hijos) > 1:
            sal.append((f"{sangria}{flecha}Se cumplen todas estas submetas:\n", "tenue"))
            nivel += 1
        for h in n.hijos:
            sal += _lineas_prueba(h, b, nivel)
        return sal
    lit = f"{b.lit(n.clave, n.valor)}   ({b.frase_lit(n.clave, n.valor)})"
    if n.tipo == "hecho":
        return [(f"{sangria}{flecha}{lit}\n", "ok"), (f"{sangria}      es un hecho: {n.regla.rotulo} ({n.regla.texto})\n", "tenue")]
    sal = [(f"{sangria}{flecha}{lit}\n", "ok"),
           (f"{sangria}      por {n.regla.rotulo} ({n.regla.texto})"
            f"{', que obliga a ese valor si se cumple:' if n.hijos else ', que lo garantiza por sí sola'}\n", "paso")]
    for h in n.hijos:
        sal += _lineas_prueba(h, b, nivel + 1)
    return sal


def _hablar_nodo(n: NodoPrueba, b: Base) -> str:
    if n.tipo == "o":
        return _hablar_nodo(n.hijos[0], b)
    if n.tipo == "y":
        return " y ".join(_hablar_nodo(h, b) for h in n.hijos)
    lit = b.frase_lit(n.clave, n.valor)
    if n.tipo == "hecho":
        return f"{lit} es un hecho"
    if not n.hijos:
        return f"{lit}, por la regla {n.regla.rotulo}"
    return f"{lit}, por la regla {n.regla.rotulo}, porque " + " y ".join(_hablar_nodo(h, b) for h in n.hijos)


def atras(meta: str, ids: list[str] | None = None) -> ResultadoAtras:
    b = Base(ids)
    res = ResultadoAtras(meta=meta, base=b)
    if not b.reglas:
        res.mensaje = "No hay reglas ni hechos con qué demostrar."
        return res
    analisis = logica.analizar(meta)
    formula = analisis["formula"]
    if formula is None:
        res.mensaje = "No entendí la meta. Escríbela como una proposición, por ejemplo «voy a trabajar»."
        return res
    desconocidos = [frase for clave, frase in analisis["atomos"] if clave not in b.letras]
    if desconocidos:
        res.estado = "desconocida"
        res.mensaje = ("La meta menciona «" + "», «".join(desconocidos) +
                       "», que no aparece en ninguna regla ni hecho; no se puede demostrar.")
        return res

    res.formula = logica.formatear(formula, b.letras)
    probador = _Probador(b)
    prueba = probador.demostrar(_nnf(formula, True))
    if prueba is not None:
        res.estado, res.prueba = "demostrada", prueba
        return res
    res.motivos = list(dict.fromkeys(probador.registro))
    contraria = _Probador(b).demostrar(_nnf(formula, False))
    if contraria is not None:
        res.estado, res.prueba = "refutada", contraria
    else:
        res.estado = "indeterminada"
    return res
