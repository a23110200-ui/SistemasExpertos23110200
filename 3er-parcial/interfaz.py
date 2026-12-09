from __future__ import annotations

import sys
import queue
import threading
from collections import namedtuple

try:
    import tkinter as tk
    from tkinter import font as tkfont
    from tkinter import messagebox, ttk
except ModuleNotFoundError:
    sys.exit("A esta instalación de Python le falta tkinter.")

import asistente
import encadenamiento
import proposiciones as logica
import voz

sys.setrecursionlimit(10000)  # el acomodo del árbol es recursivo

TIPO_UI = "Segoe UI"
TIPO_MONO = "Consolas"

# ───────────── paleta (tema oscuro) ─────────────
FONDO = "#0F172A"
CABECERA = "#020617"
SUPERFICIE = "#1E293B"
LINEA = "#334155"
TINTA = "#E2E8F0"
TENUE = "#94A3B8"
TRAZO = "#475569"
CAMPO = "#0F172A"
BARRA_HERR = "#273449"
ACENTO = "#3B82F6"

Estilo = namedtuple("Estilo", "fondo borde texto")
OK = Estilo("#064E3B", "#10B981", "#6EE7B7")        # rama abierta
MAL = Estilo("#450A0A", "#EF4444", "#FCA5A5")       # rama cerrada
NODO = Estilo("#1E1B4B", "#818CF8", "#C7D2FE")      # fórmula derivada
REGLA = Estilo("#082F49", "#38BDF8", "#BAE6FD")     # regla inicial

# (normal, al pasar el mouse, letra)
TONOS = {
    "primario": ("#334155", "#475569", "#E2E8F0"),
    "peligro": ("#4C1D1D", "#6B2525", "#FCA5A5"),
    "pestana": (CABECERA, "#1E293B", "#94A3B8"),
    "pestana_activa": (ACENTO, ACENTO, "#FFFFFF"),
}

TEXTO_EJEMPLO = "\n".join([
    "Si es de día, entonces voy a trabajar",
    "Si llueve, entonces no voy a trabajar",
    "Es de día",
])


# ───────────── piezas reutilizables ─────────────

def caja_redondeada(lienzo, x0, y0, x1, y1, radio, **estilo):
    """Rectángulo con esquinas redondas (polígono suavizado)."""
    r = max(0, min(radio, (x1 - x0) / 2, (y1 - y0) / 2))
    puntos = [(x0 + r, y0), (x1 - r, y0), (x1, y0), (x1, y0 + r),
              (x1, y1 - r), (x1, y1), (x1 - r, y1), (x0 + r, y1),
              (x0, y1), (x0, y1 - r), (x0, y0 + r), (x0, y0)]
    plano = [valor for par in puntos for valor in par]
    return lienzo.create_polygon(plano, smooth=True, **estilo)


def rotular(padre, contenido, tam=10, negrita=False, color=TINTA, fondo=SUPERFICIE, mono=False, **extra):
    tipo = (TIPO_MONO if mono else TIPO_UI, tam) + (("bold",) if negrita else ())
    return tk.Label(padre, text=contenido, font=tipo, fg=color, bg=fondo, **extra)


def barra_desplazamiento(padre, eje, widget):
    """Scrollbar ttk ya conectada al widget (eje: 'x' o 'y')."""
    if eje == "y":
        barra = ttk.Scrollbar(padre, orient=tk.VERTICAL, command=widget.yview)
        widget.configure(yscrollcommand=barra.set)
    else:
        barra = ttk.Scrollbar(padre, orient=tk.HORIZONTAL, command=widget.xview)
        widget.configure(xscrollcommand=barra.set)
    return barra


def volcar_texto(widget: tk.Text, contenido: str) -> None:
    """Escribe en un Text de solo lectura."""
    widget.config(state=tk.NORMAL)
    widget.delete("1.0", tk.END)
    widget.insert("1.0", contenido)
    widget.config(state=tk.DISABLED)


ETIQUETAS_TEXTO = {
    "titulo": dict(font=(TIPO_UI, 10, "bold"), spacing1=10, spacing3=2),
    "ok": dict(foreground=OK.texto),
    "mal": dict(foreground=MAL.texto),
    "tenue": dict(foreground=TENUE),
    "paso": dict(foreground="#FDE68A"),
    "tu": dict(foreground="#93C5FD", font=(TIPO_UI, 10, "bold"), spacing1=8),
    "sistema": dict(foreground=OK.texto, font=(TIPO_UI, 10, "bold"), spacing1=8),
}


def caja_resultados(padre, tam=10) -> tk.Text:
    """Text de solo lectura con scroll y colores para mostrar resultados."""
    texto = tk.Text(padre, wrap=tk.WORD, font=(TIPO_MONO, tam), bg=SUPERFICIE, fg=TINTA, relief=tk.FLAT,
                    state=tk.DISABLED, padx=14, pady=10, highlightthickness=0, cursor="arrow")
    barra_desplazamiento(padre, "y", texto).pack(side="right", fill="y")
    texto.pack(side="left", fill="both", expand=True)
    for nombre, opciones in ETIQUETAS_TEXTO.items():
        texto.tag_configure(nombre, **opciones)
    return texto


def volcar_lineas(widget: tk.Text, lineas, borrar=True) -> None:
    """Muestra [(texto, etiqueta)] en un Text de solo lectura."""
    widget.config(state=tk.NORMAL)
    if borrar:
        widget.delete("1.0", tk.END)
    for contenido, etiqueta in lineas:
        widget.insert(tk.END, contenido, (etiqueta,) if etiqueta else ())
    widget.config(state=tk.DISABLED)
    widget.see(tk.END if not borrar else "1.0")


def campo_texto(padre, variable) -> tk.Entry:
    return tk.Entry(padre, textvariable=variable, font=(TIPO_UI, 12), bg=CAMPO, fg=TINTA, insertbackground=TINTA,
                    relief=tk.FLAT, highlightthickness=1, highlightbackground=LINEA, highlightcolor=ACENTO)


def escuchar_async(widget, al_texto, al_error):
    """Escucha el micrófono en otro hilo y devuelve el resultado en el hilo de Tk (por una cola)."""
    cola: queue.Queue = queue.Queue()

    def trabajo():
        try:
            cola.put(("ok", voz.escuchar()))
        except voz.ErrorVoz as fallo:
            cola.put(("error", str(fallo)))
        except Exception as fallo:  # cualquier problema de audio
            cola.put(("error", f"Error de audio: {fallo}"))

    def revisar():
        try:
            tipo, dato = cola.get_nowait()
        except queue.Empty:
            widget.after(120, revisar)
            return
        (al_texto if tipo == "ok" else al_error)(dato)

    threading.Thread(target=trabajo, daemon=True).start()
    widget.after(120, revisar)


def decir(texto: str) -> None:
    """Lee el texto en voz alta; si no se puede, avisa por qué."""
    try:
        voz.hablar(texto)
    except voz.ErrorVoz as fallo:
        messagebox.showwarning("Voz", str(fallo))


def aplicar_tema_ttk(raiz):
    """Los widgets ttk no hacen caso a bg/fg normales; se les da estilo aparte."""
    estilo = ttk.Style(raiz)
    estilo.theme_use("clam")
    for eje in ("Vertical", "Horizontal"):
        nombre = f"{eje}.TScrollbar"
        estilo.configure(nombre, background=TRAZO, troughcolor=FONDO, bordercolor=FONDO,
                         lightcolor=TRAZO, darkcolor=TRAZO, arrowcolor=TINTA)
        estilo.map(nombre, background=[("active", "#64748B")])
    estilo.configure("TCheckbutton", background=SUPERFICIE, foreground=TINTA, focuscolor=SUPERFICIE)
    estilo.map("TCheckbutton", background=[("active", SUPERFICIE)], foreground=[("active", TINTA)],
               indicatorcolor=[("selected", ACENTO), ("!selected", CAMPO)])


def lista_atomos(ids=None) -> str:
    _, por_letra = logica.asignar_letras(ids)
    return "\n".join(f"  {letra} = {frase}" for letra, frase in por_letra.items()) or "  (sin átomos)"


def lista_reglas(ids=None) -> str:
    filas = logica.lineas_reglas(ids)
    return "\n".join(f"  {rot}: {formula}" for rot, formula, _ in filas) or "  (sin reglas)"


class Boton(tk.Canvas):
    """Botón en forma de pastilla dibujado sobre un Canvas."""

    def __init__(self, padre, rotulo, accion=None, tono="primario", alto=32, ancho=None):
        self._tipo = (TIPO_UI, 9, "bold")
        ancho = ancho or tkfont.Font(font=self._tipo).measure(rotulo) + 24
        super().__init__(padre, width=ancho, height=alto, bg=padre.cget("bg"),
                         highlightthickness=0, bd=0, cursor="hand2" if accion else "arrow")
        self._medidas = (ancho, alto)
        self._rotulo = rotulo
        self._accion = accion
        self._tono = tono
        for evento, encima in (("<Enter>", True), ("<Leave>", False)):
            self.bind(evento, lambda _ev, e=encima: self._pintar(e))
        self.bind("<ButtonRelease-1>", self._al_soltar)
        self._pintar(False)

    def cambiar_tono(self, tono):
        self._tono = tono
        self._pintar(False)

    def _pintar(self, encima):
        normal, resalte, letra = TONOS.get(self._tono, TONOS["primario"])
        relleno = resalte if (encima and self._accion) else normal
        w, h = self._medidas
        self.delete(tk.ALL)
        caja_redondeada(self, 1, 1, w - 1, h - 1, h // 2, fill=relleno, outline=relleno)
        self.create_text(w / 2, h / 2, text=self._rotulo, fill=letra, font=self._tipo)

    def _al_soltar(self, ev):
        w, h = self._medidas
        if self._accion and 0 <= ev.x <= w and 0 <= ev.y <= h:
            self._accion()


class Panel(tk.Frame):
    """Marco con fondo de superficie y borde fino."""

    def __init__(self, padre, **extra):
        super().__init__(padre, bg=SUPERFICIE, highlightthickness=1,
                         highlightbackground=LINEA, highlightcolor=LINEA, **extra)


class Pagina(tk.Frame):
    """Cada pestaña hereda de aquí; al_abrir() se llama cada vez que se muestra."""

    def __init__(self, padre):
        super().__init__(padre, bg=FONDO)

    def al_abrir(self):
        pass


# ───────────── pestaña: Agregar ─────────────

class PaginaAgregar(Pagina):
    def __init__(self, padre):
        super().__init__(padre)
        self.columnconfigure(0, weight=1)
        self.rowconfigure(1, weight=1)

        arriba = Panel(self)
        arriba.grid(row=0, column=0, sticky="ew", padx=28, pady=(24, 12))
        rotular(arriba, "Agregar Reglas y Hechos", 14, True).pack(anchor="w", padx=24, pady=(16, 2))
        rotular(arriba, "Escribe una regla o hecho por línea. Conectores: y, o, no, si...entonces, si y solo si",
                color=TENUE).pack(anchor="w", padx=24, pady=(0, 8))

        self.caja = tk.Text(arriba, height=5, wrap=tk.WORD, font=(TIPO_UI, 11), bg=CAMPO, fg=TINTA,
                            insertbackground=TINTA, relief=tk.FLAT, padx=12, pady=10,
                            highlightthickness=1, highlightbackground=LINEA, highlightcolor=ACENTO)
        self.caja.pack(fill="x", padx=24, pady=(0, 10))
        self.caja.bind("<Control-Return>", self._atajo)

        botones = tk.Frame(arriba, bg=SUPERFICIE)
        botones.pack(fill="x", padx=24, pady=(0, 16))
        Boton(botones, "Guardar Reglas", self.procesar).pack(side="left")
        Boton(botones, "Cargar ejemplo", self._poner_ejemplo).pack(side="left", padx=8)
        Boton(botones, "🎤 Dictar", self._dictar).pack(side="left")
        self.aviso_voz = rotular(botones, "", 9, color=TENUE)
        self.aviso_voz.pack(side="left", padx=10)

        abajo = Panel(self)
        abajo.grid(row=1, column=0, sticky="nsew", padx=28, pady=(0, 24))
        rotular(abajo, "Resultado del Procesamiento", 11, True).pack(anchor="w", padx=24, pady=(12, 6))
        self.salida = tk.Text(abajo, wrap=tk.WORD, font=(TIPO_MONO, 10), bg=SUPERFICIE, fg=TINTA,
                              relief=tk.FLAT, state=tk.DISABLED, highlightthickness=0)
        self.salida.pack(fill="both", expand=True, padx=24, pady=(0, 12))

    def al_abrir(self):
        self.caja.focus_set()

    def _poner_ejemplo(self):
        self.caja.delete("1.0", tk.END)
        self.caja.insert("1.0", TEXTO_EJEMPLO)

    def _dictar(self):
        self.aviso_voz.config(text="🎤 Escuchando… habla ahora")
        escuchar_async(self, self._al_dictar, lambda mensaje: self.aviso_voz.config(text=mensaje))

    def _al_dictar(self, texto):
        previo = self.caja.get("1.0", "end-1c")
        if previo and not previo.endswith("\n"):
            self.caja.insert("end-1c", "\n")
        self.caja.insert("end-1c", texto + "\n")
        self.aviso_voz.config(text=f"Dictado: «{texto}»")

    def _atajo(self, _ev):
        self.procesar()
        return tk.BREAK  # evita que Ctrl+Enter meta un salto de línea

    def procesar(self):
        lineas = [x for x in map(str.strip, self.caja.get("1.0", tk.END).splitlines()) if x]
        if len(lineas) == 0:
            return
        registradas, avisos = 0, []
        for escrita in lineas:
            resultado = logica.agregar_regla(escrita)
            if resultado is None:
                avisos.append(f"  · «{escrita}»: no se encontró ninguna proposición.")
                continue
            registradas += 1
            avisos.extend(f"  · «{escrita}»: {a}" for a in resultado["analisis"]["advertencias"])
        self.caja.delete("1.0", tk.END)

        bloques = [f"Se procesaron {len(lineas)} línea(s). Reglas registradas: {registradas}."]
        if avisos:
            bloques.append("Avisos:\n" + "\n".join(avisos))
        bloques.append("Tabla de átomos:\n" + lista_atomos())
        bloques.append("Reglas:\n" + lista_reglas())
        bloques.append("Ve a la pestaña 'Árbol Semántico' para ver el tableau.")
        volcar_texto(self.salida, "\n\n".join(bloques))


# ───────────── pestaña: Reglas ─────────────

class ListaDesplazable(tk.Frame):
    """Frame con scroll vertical; los hijos se meten en self.interior."""

    def __init__(self, padre):
        super().__init__(padre, bg=SUPERFICIE)
        self.rowconfigure(0, weight=1)
        self.columnconfigure(0, weight=1)
        self._lienzo = tk.Canvas(self, bg=SUPERFICIE, highlightthickness=0)
        self._lienzo.grid(row=0, column=0, sticky="nsew")
        barra_desplazamiento(self, "y", self._lienzo).grid(row=0, column=1, sticky="ns")

        self.interior = tk.Frame(self._lienzo, bg=SUPERFICIE)
        ventana = self._lienzo.create_window(0, 0, window=self.interior, anchor="nw")
        self._lienzo.bind("<Configure>", lambda ev: self._lienzo.itemconfigure(ventana, width=ev.width))
        self.interior.bind("<Configure>",
                           lambda _ev: self._lienzo.configure(scrollregion=self._lienzo.bbox(tk.ALL)))

    def vaciar(self):
        for hijo in self.interior.winfo_children():
            hijo.destroy()


class PaginaReglas(Pagina):
    def __init__(self, padre):
        super().__init__(padre)
        self.columnconfigure(0, weight=1)
        self.rowconfigure(2, weight=1)

        encabezado = tk.Frame(self, bg=FONDO)
        encabezado.grid(row=0, column=0, sticky="ew", padx=28, pady=(24, 10))
        rotular(encabezado, "Reglas Almacenadas", 14, True, fondo=FONDO).pack(side="left")
        Boton(encabezado, "Eliminar todas", self._borrar_todo, tono="peligro", alto=28).pack(side="right")

        self.resumen_atomos = rotular(self, "", 10, color=TINTA, fondo=FONDO, mono=True,
                                      justify="left", anchor="w")
        self.resumen_atomos.grid(row=1, column=0, sticky="ew", padx=28, pady=(0, 8))

        self.lista = ListaDesplazable(self)
        self.lista.grid(row=2, column=0, sticky="nsew", padx=28, pady=(0, 24))

    def al_abrir(self):
        self.lista.vaciar()

        if not logica.almacen:
            self.resumen_atomos.config(text="")
            rotular(self.lista.interior, "No hay reglas almacenadas.", 11, color=TENUE, pady=30).pack()
            return

        self.resumen_atomos.config(text="Átomos:\n" + lista_atomos())
        for (rot, formula, escrito), id_regla in zip(logica.lineas_reglas(), logica.almacen):
            tarjeta = Panel(self.lista.interior)
            tarjeta.pack(fill="x", padx=14, pady=7)
            rotular(tarjeta, f"{rot}:  {formula}\nOriginal: {escrito}", 10, True,
                    justify="left", anchor="w").pack(side="left", padx=12, pady=10)
            Boton(tarjeta, "Eliminar", lambda i=id_regla: self._borrar(i), tono="peligro",
                  alto=28).pack(side="right", padx=12, pady=10)

    def _borrar(self, id_regla):
        if messagebox.askyesno("Eliminar Regla", f"¿Deseas eliminar la regla {logica.rotulo(id_regla)}?"):
            logica.quitar_regla(id_regla)
            self.al_abrir()

    def _borrar_todo(self):
        if logica.almacen and messagebox.askyesno("Eliminar todas", "¿Deseas eliminar todas las reglas?"):
            logica.vaciar_reglas()
            self.al_abrir()


# ───────────── pestaña: Árbol (tableau) ─────────────

class PaginaTableau(Pagina):
    V_BASE = 56        # separación vertical entre filas
    ALTO_BASE = 30     # alto de cada caja
    MARGEN_BASE = 12   # margen interno horizontal de las cajas
    HUECO_BASE = 26    # hueco entre ramas vecinas

    def __init__(self, padre):
        super().__init__(padre)
        self.escala = 1.0
        self.casillas: dict[str, tk.BooleanVar] = {}
        self.tableau = None
        self.paso = 0               # hasta qué paso se muestra el árbol
        self._tipos: dict = {}      # caché de fuentes
        self._ancho_visto = 0
        self.columnconfigure(0, weight=1)
        self.rowconfigure(2, weight=1)

        # título arriba; los botones de paso y zoom van sobre el árbol
        cabecera = tk.Frame(self, bg=FONDO)
        cabecera.grid(row=0, column=0, sticky="ew", padx=28, pady=(16, 6))
        rotular(cabecera, "Tableau Semántico", 13, True, fondo=FONDO).pack(side="left")
        rotular(cabecera, "Arrastra para moverte · Ctrl + rueda = zoom", 9, color=TENUE,
                fondo=FONDO).pack(side="right")

        selector = Panel(self)
        selector.grid(row=1, column=0, sticky="ew", padx=28, pady=(2, 6))
        self.zona_casillas = tk.Frame(selector, bg=SUPERFICIE)
        self.zona_casillas.pack(fill="x", padx=12, pady=6)

        cuerpo = tk.Frame(self, bg=FONDO)
        cuerpo.grid(row=2, column=0, sticky="nsew", padx=28, pady=(0, 16))
        cuerpo.columnconfigure(1, weight=1)
        cuerpo.rowconfigure(0, weight=1)

        # panel de la izquierda: átomos, reglas, resultado y pasos
        lateral = Panel(cuerpo, width=340)
        lateral.grid(row=0, column=0, sticky="ns", padx=(0, 10))
        lateral.pack_propagate(False)
        self.resumen = tk.Text(lateral, wrap=tk.WORD, font=(TIPO_MONO, 9), bg=SUPERFICIE, fg=TINTA,
                               relief=tk.FLAT, state=tk.DISABLED, padx=10, pady=8, cursor="arrow",
                               highlightthickness=0)
        barra_desplazamiento(lateral, "y", self.resumen).pack(side="right", fill="y")
        self.resumen.pack(side="left", fill="both", expand=True)
        etiquetas = {
            "titulo": dict(font=(TIPO_UI, 10, "bold"), spacing1=10, spacing3=2),
            "ok": dict(foreground=OK.texto, font=(TIPO_MONO, 9, "bold")),
            "mal": dict(foreground=MAL.texto, font=(TIPO_MONO, 9, "bold")),
            "tenue": dict(foreground=TENUE),
            "actual": dict(background=LINEA),
        }
        for nombre, opciones in etiquetas.items():
            self.resumen.tag_configure(nombre, **opciones)

        # panel de la derecha: barra de herramientas + árbol
        derecha = Panel(cuerpo)
        derecha.grid(row=0, column=1, sticky="nsew")
        derecha.rowconfigure(1, weight=1)
        derecha.columnconfigure(0, weight=1)

        herramientas = tk.Frame(derecha, bg=BARRA_HERR)
        herramientas.grid(row=0, column=0, columnspan=2, sticky="ew")
        Boton(herramientas, "◀ Paso", lambda: self.mover_paso(-1), alto=26).pack(side="left", padx=(10, 4), pady=6)
        self.indicador = rotular(herramientas, "", 9, True, fondo=BARRA_HERR, width=12)
        self.indicador.pack(side="left")
        Boton(herramientas, "Paso ▶", lambda: self.mover_paso(1), alto=26).pack(side="left", padx=4)
        Boton(herramientas, "Árbol completo", self.ver_completo, alto=26).pack(side="left", padx=4)
        for rotulo_b, accion, relleno in (("Zoom +", lambda: self.cambiar_escala(1.2), (4, 10)),
                                          ("Zoom -", lambda: self.cambiar_escala(0.8), 4),
                                          ("Ajustar", self.ajustar, 4)):
            Boton(herramientas, rotulo_b, accion, alto=26).pack(side="right", padx=relleno)

        self.lienzo = tk.Canvas(derecha, bg=SUPERFICIE, highlightthickness=0)
        self.lienzo.grid(row=1, column=0, sticky="nsew")
        barra_desplazamiento(derecha, "y", self.lienzo).grid(row=1, column=1, sticky="ns")
        barra_desplazamiento(derecha, "x", self.lienzo).grid(row=2, column=0, sticky="ew")

        # arrastrar para moverse, rueda para scroll, Ctrl+rueda para zoom
        gestos = {
            "<ButtonPress-1>": lambda ev: self.lienzo.scan_mark(ev.x, ev.y),
            "<B1-Motion>": lambda ev: self.lienzo.scan_dragto(ev.x, ev.y, gain=1),
            "<MouseWheel>": lambda ev: self.lienzo.yview_scroll(self._sentido(ev), "units"),
            "<Shift-MouseWheel>": lambda ev: self.lienzo.xview_scroll(self._sentido(ev), "units"),
            "<Control-MouseWheel>": lambda ev: self.cambiar_escala(1.15 if ev.delta > 0 else 0.85),
            "<Configure>": self._al_cambiar_tamano,
        }
        for evento, manejador in gestos.items():
            self.lienzo.bind(evento, manejador)

    @staticmethod
    def _sentido(ev) -> int:
        return -1 if ev.delta > 0 else 1

    # ---- controles ----
    def _al_cambiar_tamano(self, ev):
        if ev.width != self._ancho_visto:  # solo si cambió el ancho (para recentrar)
            self._ancho_visto = ev.width
            self.after_idle(self.pintar_arbol)

    def cambiar_escala(self, factor):
        self.escala = min(3.0, max(0.2, self.escala * factor))
        self.pintar_arbol()

    def _ir_al_paso(self, destino):
        self.paso = destino
        self.actualizar_resumen()
        self.pintar_arbol()

    def mover_paso(self, delta):
        if self.tableau is not None:
            self._ir_al_paso(min(self.tableau.total_pasos, max(0, self.paso + delta)))

    def ver_completo(self):
        if self.tableau is not None:
            self._ir_al_paso(self.tableau.total_pasos)

    def al_abrir(self):
        for hijo in self.zona_casillas.winfo_children():
            hijo.destroy()
        self.casillas.clear()
        rotular(self.zona_casillas, "Reglas a incluir:", 9, True).pack(side="left", padx=(0, 10))

        if not logica.almacen:
            rotular(self.zona_casillas, "(No hay reglas guardadas)", 9, color=TENUE).pack(side="left")
            self.recalcular()
            return

        tk.Button(self.zona_casillas, text="Todas", font=(TIPO_UI, 8), command=self._alternar_todas,
                  bg=LINEA, fg=TINTA, activebackground=TRAZO, activeforeground=TINTA,
                  relief=tk.FLAT, bd=0, padx=8).pack(side="left", padx=4)

        for (rot, formula, _), id_regla in zip(logica.lineas_reglas(), logica.almacen):
            marca = tk.BooleanVar(value=True)
            self.casillas[id_regla] = marca
            ttk.Checkbutton(self.zona_casillas, text=f"{rot} ({formula})", variable=marca,
                            command=self.recalcular).pack(side="left", padx=6)
        self.recalcular()

    def _alternar_todas(self):
        nuevo_valor = not all(m.get() for m in self.casillas.values())
        for marca in self.casillas.values():
            marca.set(nuevo_valor)
        self.recalcular()

    def _ids_marcados(self):
        return [i for i, marca in self.casillas.items() if marca.get()]

    def recalcular(self):
        self.tableau = logica.construir_tableau(self._ids_marcados())
        self.paso = self.tableau.total_pasos if self.tableau else 0
        self.actualizar_resumen()
        self.pintar_arbol()

    def ajustar(self):
        if self.tableau is None:
            return
        ancho_disp = max(self.lienzo.winfo_width(), 400) - 60
        alto_disp = max(self.lienzo.winfo_height(), 300) - 60

        def cabe(z):
            medidas = self._acomodar(z)
            return medidas["ancho"] <= ancho_disp and medidas["alto"] <= alto_disp

        base = self._acomodar(1.0)
        z = max(0.2, min(1.5, ancho_disp / base["ancho"], alto_disp / base["alto"]))
        # la fuente tiene un tamaño mínimo, así que se afina hasta que quepa
        for _ in range(12):
            if cabe(z) or z <= 0.2:
                break
            z = max(0.2, z * 0.9)
        # y si sobra espacio, se agranda lo que se pueda
        while z < 1.5 and cabe(z * 1.06):
            z *= 1.06
        self.escala = z
        self.pintar_arbol()
        self.lienzo.xview_moveto(0)
        self.lienzo.yview_moveto(0)

    # ---- panel de resumen ----
    def actualizar_resumen(self):
        t = self.tableau
        trozos: list[tuple[str, str]] = []  # (texto, etiqueta)

        if t is None:
            self.indicador.config(text="")
            trozos.append(("Selecciona al menos una regla para construir el tableau.", "tenue"))
        else:
            ids = self._ids_marcados()
            self.indicador.config(text=f"Paso {self.paso} / {t.total_pasos}")
            trozos += [("Tabla de átomos\n", "titulo"), (lista_atomos(ids) + "\n", "")]
            trozos += [("Reglas (todas verdaderas)\n", "titulo"), (lista_reglas(ids) + "\n", "")]
            trozos.append(("Resultado\n", "titulo"))
            trozos += self._trozos_resultado(t)
            trozos.append(("Pasos\n", "titulo"))
            if not t.pasos:
                trozos.append(("  (no hubo nada que desarrollar)\n", "tenue"))
            for numero, nodo, regla in t.pasos:
                prefijo = f"{nodo.rotulo}: " if nodo.rotulo else ""
                trozos.append((f"  {numero}. {prefijo}{t.texto(nodo)}  [{regla}]\n",
                               "actual" if numero == self.paso else ""))
            trozos.append(("\n✓n = fórmula ya aplicada en el paso n\n"
                           "✕ = rama cerrada (átomo y su negación)\n○ = rama abierta", "tenue"))

        self.resumen.config(state=tk.NORMAL)
        self.resumen.delete("1.0", tk.END)
        for contenido, etiqueta in trozos:
            self.resumen.insert(tk.END, contenido, (etiqueta,) if etiqueta else ())
        self.resumen.config(state=tk.DISABLED)

    def _trozos_resultado(self, t):
        if t.truncado:
            return [("El árbol es demasiado grande y se cortó; el resultado no es concluyente.\n", "mal")]
        if self.paso < t.total_pasos:
            return [("(construcción en curso; avanza hasta el último paso)\n", "tenue")]
        r = t.resumen()
        total = len(r["abiertas"]) + r["n_cerradas"]
        trozos = [(f"Ramas: {total}  (✕ cerradas: {r['n_cerradas']}, ○ abiertas: {len(r['abiertas'])})\n", "")]
        if not r["consistente"]:
            trozos.append(("La base de conocimiento es INCONSISTENTE: todas las ramas se cierran; "
                           "ninguna asignación hace verdaderas todas las reglas.\n", "mal"))
            return trozos
        trozos.append(("La base de conocimiento es CONSISTENTE: hay al menos una rama abierta.\n", "ok"))
        trozos.append(("Condiciones en las que todas las reglas se cumplen:\n", ""))
        trozos += [(f"  Rama {n}: {self._asignacion(h)}\n", "ok") for n, h in enumerate(r["abiertas"], 1)]
        return trozos

    def _asignacion(self, hoja) -> str:
        valores, libres = self.tableau.modelo(hoja)
        partes = [f"{letra} = {'V' if v else 'F'}" for letra, v in valores.items()]
        partes += [f"{letra} = libre" for letra in libres]
        return ", ".join(partes)

    # ---- dibujo ----
    def _fuente(self, zoom, tam, negrita=False):
        px = max(5, round(tam * 1.33 * zoom))  # en píxeles, para que escale parejo
        if (px, negrita) not in self._tipos:
            self._tipos[(px, negrita)] = tkfont.Font(family=TIPO_UI, size=-px,
                                                     weight="bold" if negrita else "normal")
        return self._tipos[(px, negrita)]

    def _texto_nodo(self, nodo) -> str:
        s = self.tableau.texto(nodo)
        if nodo.rotulo:
            s = f"{nodo.rotulo}: {s}"
        if nodo.aplicado is not None and nodo.aplicado <= self.paso:
            s += f"  ✓{nodo.aplicado}"
        return s

    def _texto_marca(self, hoja, estado):
        """Líneas de la cajita bajo una hoja: ✕ si cerró, ○ si quedó abierta (solo al final)."""
        if estado == "cerrada":
            letra = self.tableau.letras[hoja.conflicto]
            return [f"✕  {letra} y ¬{letra}"]
        if estado == "abierta":
            asignaciones = self._asignacion(hoja).split(", ")
            renglones = [", ".join(asignaciones[i:i + 3]) for i in range(0, len(asignaciones), 3)]
            return ["○ abierta", *renglones]
        return None

    def _acomodar(self, zoom):
        """Calcula posición de cada nodo visible y las medidas totales del dibujo."""
        t, k = self.tableau, self.paso
        f_nodo = self._fuente(zoom, 10)
        f_marca = self._fuente(zoom, 9, True)
        caja_h, sep_v = self.ALTO_BASE * zoom, self.V_BASE * zoom
        margen, hueco = self.MARGEN_BASE * zoom, self.HUECO_BASE * zoom
        alto_linea = f_marca.metrics("linespace")

        def hijos_visibles(n):
            return [h for h in n.hijos if h.paso <= k]

        orden, pila = [], [t.raiz]  # preorden
        while pila:
            n = pila.pop()
            orden.append(n)
            pila.extend(reversed(hijos_visibles(n)))

        # estado de cada nodo: cerrada / abierta / pendiente (de abajo hacia arriba)
        estado = {}
        terminado = k >= t.total_pasos and not t.truncado
        for n in reversed(orden):
            hs = hijos_visibles(n)
            if not hs:
                estado[n.id] = ("cerrada" if n.cierre is not None
                                else "abierta" if terminado else "pendiente")
                continue
            hijos_est = {estado[h.id] for h in hs}
            estado[n.id] = ("cerrada" if hijos_est == {"cerrada"}
                            else "abierta" if "abierta" in hijos_est else "pendiente")

        datos, ancho_mayor = {}, 0
        for n in orden:
            texto = self._texto_nodo(n)
            w = f_nodo.measure(texto) + 2 * margen
            marca = None if hijos_visibles(n) else self._texto_marca(n, estado[n.id])
            w_marca = max(f_marca.measure(r) for r in marca) + 2 * margen if marca else 0
            datos[n.id] = {"texto": texto, "w": w, "marca": marca, "w_marca": w_marca}
            ancho_mayor = max(ancho_mayor, w, w_marca)
        ranura = ancho_mayor + hueco

        hojas_contadas = [0]

        def colocar(n, nivel):
            hs = hijos_visibles(n)
            if hs:
                xs = [colocar(h, nivel + 1) for h in hs]
                x = (xs[0] + xs[-1]) / 2
            else:
                x = hojas_contadas[0] * ranura + ranura / 2
                hojas_contadas[0] += 1
            datos[n.id]["x"] = x
            datos[n.id]["y"] = nivel * sep_v + caja_h / 2
            return x

        colocar(t.raiz, 0)

        alto_total = 0
        for d in datos.values():
            bajo = d["y"] + caja_h / 2
            if d["marca"]:
                bajo += sep_v / 2 + len(d["marca"]) * alto_linea + 12 * zoom
            alto_total = max(alto_total, bajo)

        return {"datos": datos, "estado": estado, "orden": orden, "hijos": hijos_visibles,
                "ancho": max(hojas_contadas[0] * ranura, 1), "alto": max(alto_total, 1),
                "caja_h": caja_h, "sep_v": sep_v, "alto_linea": alto_linea,
                "f_nodo": f_nodo, "f_marca": f_marca}

    def pintar_arbol(self, *_):
        lienzo = self.lienzo
        lienzo.delete(tk.ALL)
        if self.tableau is None:
            lienzo.create_text(30, 30, anchor="nw", fill=TENUE, font=(TIPO_UI, 11),
                               text="Agrega reglas y selecciona al menos una para ver su tableau.")
            lienzo.configure(scrollregion=(0, 0, 1, 1))
            return

        z = self.escala
        plano = self._acomodar(z)
        desde_x = max(30.0, (max(lienzo.winfo_width(), 1) - plano["ancho"]) / 2)
        desde_y = 24 * z
        self._pintar_aristas(plano, desde_x, desde_y, max(1, int(2 * z)))
        self._pintar_nodos(plano, desde_x, desde_y, z)
        lienzo.configure(scrollregion=(0, 0, max(desde_x + plano["ancho"] + 30, lienzo.winfo_width()),
                                       desde_y + plano["alto"] + 40 * z))

    def _pintar_aristas(self, plano, ox, oy, grosor):
        color_de = {"cerrada": MAL.borde, "abierta": OK.borde, "pendiente": TRAZO}
        datos, mitad = plano["datos"], plano["caja_h"] / 2
        for padre in plano["orden"]:
            p = datos[padre.id]
            for hijo in plano["hijos"](padre):
                h = datos[hijo.id]
                self.lienzo.create_line(ox + p["x"], oy + p["y"] + mitad, ox + h["x"], oy + h["y"] - mitad,
                                        fill=color_de[plano["estado"][hijo.id]], width=grosor)

    def _pintar_nodos(self, plano, ox, oy, z):
        lienzo = self.lienzo
        datos, estado = plano["datos"], plano["estado"]
        caja_h, sep_v = plano["caja_h"], plano["sep_v"]
        radio = max(3, int(10 * z))
        for nodo in plano["orden"]:
            d = datos[nodo.id]
            x, y = ox + d["x"], oy + d["y"]
            look = REGLA if nodo.rotulo else NODO
            borde = {"cerrada": MAL.borde, "abierta": OK.borde}.get(estado[nodo.id], look.borde)
            caja_redondeada(lienzo, x - d["w"] / 2, y - caja_h / 2, x + d["w"] / 2, y + caja_h / 2, radio,
                            fill=look.fondo, outline=borde, width=max(1, int(1.5 * z)))
            lienzo.create_text(x, y, text=d["texto"], fill=look.texto, font=plano["f_nodo"])

            if not d["marca"]:
                continue
            # cajita de ✕ / ○ colgando de la hoja
            look_m = MAL if estado[nodo.id] == "cerrada" else OK
            alto_m = len(d["marca"]) * plano["alto_linea"] + 12 * z
            arriba = y + caja_h / 2 + sep_v / 2
            lienzo.create_line(x, y + caja_h / 2, x, arriba, fill=look_m.borde,
                               width=max(1, int(2 * z)), dash=(4, 3))
            caja_redondeada(lienzo, x - d["w_marca"] / 2, arriba, x + d["w_marca"] / 2, arriba + alto_m,
                            radio, fill=look_m.fondo, outline=look_m.borde, width=max(1, int(2 * z)))
            lienzo.create_text(x, arriba + alto_m / 2, text="\n".join(d["marca"]), fill=look_m.texto,
                               font=plano["f_marca"], justify="center")


# ───────────── elegir reglas (para adelante / atrás) ─────────────

class SelectorReglas(tk.Frame):
    """Fila de casillas para elegir qué reglas se usan."""

    def __init__(self, padre, al_cambiar):
        super().__init__(padre, bg=SUPERFICIE)
        self.casillas: dict[str, tk.BooleanVar] = {}
        self._al_cambiar = al_cambiar

    def refrescar(self):
        for hijo in self.winfo_children():
            hijo.destroy()
        self.casillas.clear()
        rotular(self, "Reglas a usar:", 9, True).pack(side="left", padx=(0, 10))
        if not logica.almacen:
            rotular(self, "(No hay reglas guardadas)", 9, color=TENUE).pack(side="left")
            return
        tk.Button(self, text="Todas", font=(TIPO_UI, 8), command=self._alternar, bg=LINEA, fg=TINTA,
                  activebackground=TRAZO, activeforeground=TINTA, relief=tk.FLAT, bd=0,
                  padx=8).pack(side="left", padx=4)
        for (rot, formula, _), id_regla in zip(logica.lineas_reglas(), logica.almacen):
            marca = tk.BooleanVar(value=True)
            self.casillas[id_regla] = marca
            ttk.Checkbutton(self, text=f"{rot} ({formula})", variable=marca,
                            command=self._al_cambiar).pack(side="left", padx=6)

    def _alternar(self):
        nuevo = not all(m.get() for m in self.casillas.values())
        for marca in self.casillas.values():
            marca.set(nuevo)
        self._al_cambiar()

    def ids(self) -> list[str]:
        return [i for i, marca in self.casillas.items() if marca.get()]


def encabezado_pagina(pagina, titulo, subtitulo):
    cab = tk.Frame(pagina, bg=FONDO)
    cab.grid(row=0, column=0, sticky="ew", padx=28, pady=(20, 2))
    rotular(cab, titulo, 14, True, fondo=FONDO).pack(side="left")
    rotular(pagina, subtitulo, 10, color=TENUE, fondo=FONDO, anchor="w").grid(
        row=1, column=0, sticky="ew", padx=28, pady=(0, 8))


# ───────────── pestaña: encadenamiento hacia adelante ─────────────

class PaginaAdelante(Pagina):
    def __init__(self, padre):
        super().__init__(padre)
        self.resultado = None
        self.columnconfigure(0, weight=1)
        self.rowconfigure(3, weight=1)
        encabezado_pagina(self, "Encadenamiento hacia adelante",
                          "Parte de los hechos y dispara, en orden, cada regla que obliga a que algo sea verdadero o falso.")

        marco_sel = Panel(self)
        marco_sel.grid(row=2, column=0, sticky="ew", padx=28, pady=(0, 8))
        self.selector = SelectorReglas(marco_sel, self.deducir)
        self.selector.pack(fill="x", padx=12, pady=6)

        panel = Panel(self)
        panel.grid(row=3, column=0, sticky="nsew", padx=28, pady=(0, 20))
        panel.rowconfigure(1, weight=1)
        panel.columnconfigure(0, weight=1)
        barra = tk.Frame(panel, bg=BARRA_HERR)
        barra.grid(row=0, column=0, sticky="ew")
        Boton(barra, "▶ Deducir", self.deducir, alto=26).pack(side="left", padx=(10, 4), pady=6)
        Boton(barra, "🔊 Leer resultado", self.leer, alto=26).pack(side="left", padx=4)
        zona = tk.Frame(panel, bg=SUPERFICIE)
        zona.grid(row=1, column=0, sticky="nsew")
        self.salida = caja_resultados(zona)

    def al_abrir(self):
        self.selector.refrescar()
        self.deducir()

    def deducir(self):
        self.resultado = encadenamiento.adelante(self.selector.ids())
        volcar_lineas(self.salida, self.resultado.lineas())

    def leer(self):
        if self.resultado is not None:
            decir(self.resultado.hablado())


# ───────────── pestaña: encadenamiento hacia atrás ─────────────

class PaginaAtras(Pagina):
    def __init__(self, padre):
        super().__init__(padre)
        self.resultado = None
        self.meta = tk.StringVar()
        self.columnconfigure(0, weight=1)
        self.rowconfigure(4, weight=1)
        encabezado_pagina(self, "Encadenamiento hacia atrás",
                          "Escribe (o dicta) una meta y el sistema dice si se puede demostrar, con la cadena de reglas y submetas.")

        marco_sel = Panel(self)
        marco_sel.grid(row=2, column=0, sticky="ew", padx=28, pady=(0, 8))
        self.selector = SelectorReglas(marco_sel, self.demostrar)
        self.selector.pack(fill="x", padx=12, pady=6)

        marco_meta = Panel(self)
        marco_meta.grid(row=3, column=0, sticky="ew", padx=28, pady=(0, 8))
        fila = tk.Frame(marco_meta, bg=SUPERFICIE)
        fila.pack(fill="x", padx=14, pady=(12, 4))
        fila.columnconfigure(0, weight=1)
        self.campo = campo_texto(fila, self.meta)
        self.campo.grid(row=0, column=0, sticky="ew", ipady=6, padx=(0, 10))
        self.campo.bind("<Return>", lambda _ev: self.demostrar())
        Boton(fila, "Demostrar", self.demostrar).grid(row=0, column=1, padx=3)
        Boton(fila, "🎤 Dictar meta", self._dictar).grid(row=0, column=2, padx=3)
        Boton(fila, "🔊 Leer respuesta", self.leer).grid(row=0, column=3, padx=3)
        self.aviso = rotular(marco_meta, "Ejemplos:  ¿voy a trabajar?   ·   no llueve   ·   llueve o voy a trabajar",
                             9, color=TENUE)
        self.aviso.pack(anchor="w", padx=16, pady=(0, 10))

        panel = Panel(self)
        panel.grid(row=4, column=0, sticky="nsew", padx=28, pady=(0, 20))
        self.salida = caja_resultados(panel)

    def al_abrir(self):
        self.selector.refrescar()
        self.campo.focus_set()
        if self.meta.get().strip():
            self.demostrar()

    def demostrar(self):
        meta = asistente.limpiar_meta(self.meta.get())
        if not meta:
            volcar_lineas(self.salida, [("Escribe una meta arriba y presiona Enter.", "tenue")])
            return
        self.resultado = encadenamiento.atras(meta, self.selector.ids())
        volcar_lineas(self.salida, self.resultado.lineas())

    def _dictar(self):
        self.aviso.config(text="🎤 Escuchando… di tu pregunta", fg=ACENTO)

        def listo(texto):
            texto = asistente.limpiar_meta(texto)
            self.aviso.config(text=f"Entendí: «{texto}»", fg=TENUE)
            self.meta.set(texto)
            self.demostrar()
            if self.resultado is not None:
                decir(self.resultado.hablado())

        escuchar_async(self, listo, lambda mensaje: self.aviso.config(text=mensaje, fg=MAL.texto))

    def leer(self):
        if self.resultado is not None:
            decir(self.resultado.hablado())


# ───────────── pestaña: voz ─────────────

AYUDA_VOZ = """Qué puedes decir (o escribir):

  regla  si llueve entonces no voy a trabajar
  hecho  es de día
  pregunta  voy a trabajar
  ¿voy a trabajar?
  puedes demostrar que no llueve
  deduce   /   qué se concluye
  lista las reglas
  borra todas las reglas

Sin palabra clave, una frase con «si … entonces» se guarda como regla y cualquier otra como hecho.
Si dices «pregunta …» o terminas con signo de interrogación, se toma como pregunta."""


class PaginaVoz(Pagina):
    def __init__(self, padre):
        super().__init__(padre)
        self.responder_en_voz = tk.BooleanVar(value=True)
        self.escuchando = False
        self.texto_comando = tk.StringVar()
        self.columnconfigure(0, weight=1)
        self.rowconfigure(3, weight=1)
        encabezado_pagina(self, "Interfaz de voz",
                          "Dicta reglas, hechos o preguntas por el micrófono; el sistema contesta por escrito y en voz alta.")

        control = Panel(self)
        control.grid(row=2, column=0, sticky="ew", padx=28, pady=(0, 8))
        control.columnconfigure(1, weight=1)
        self.boton_mic = Boton(control, "🎤 Hablar", self.hablar_ahora, alto=42, ancho=150)
        self.boton_mic.grid(row=0, column=0, rowspan=2, padx=(16, 14), pady=14)
        self.campo = campo_texto(control, self.texto_comando)
        self.campo.grid(row=0, column=1, sticky="ew", ipady=6, pady=(14, 4))
        self.campo.bind("<Return>", lambda _ev: self.enviar())
        Boton(control, "Enviar", self.enviar, alto=30).grid(row=0, column=2, padx=(10, 16), pady=(14, 4))
        pie = tk.Frame(control, bg=SUPERFICIE)
        pie.grid(row=1, column=1, columnspan=2, sticky="ew", pady=(0, 12))
        ttk.Checkbutton(pie, text="Responder en voz alta", variable=self.responder_en_voz).pack(side="left")
        self.estado = rotular(pie, "", 9, color=TENUE)
        self.estado.pack(side="left", padx=16)

        cuerpo = tk.Frame(self, bg=FONDO)
        cuerpo.grid(row=3, column=0, sticky="nsew", padx=28, pady=(0, 20))
        cuerpo.columnconfigure(0, weight=1)
        cuerpo.rowconfigure(0, weight=1)
        conversacion = Panel(cuerpo)
        conversacion.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
        self.registro = caja_resultados(conversacion)
        ayuda = Panel(cuerpo, width=400)
        ayuda.grid(row=0, column=1, sticky="ns")
        ayuda.pack_propagate(False)
        rotular(ayuda, AYUDA_VOZ, 9, color=TENUE, mono=True, justify="left", anchor="nw",
                wraplength=370).pack(fill="both", expand=True, padx=14, pady=12)

    def al_abrir(self):
        mic_ok, mic_msg = voz.estado_microfono()
        voz_ok, voz_msg = voz.estado_voz()
        problemas = [m for ok, m in ((mic_ok, mic_msg), (voz_ok, voz_msg)) if not ok]
        if problemas:
            self.estado.config(text="  ".join(problemas) + "  (puedes escribir los comandos)", fg=MAL.texto)
        else:
            self.estado.config(text="Micrófono y voz listos.", fg=OK.texto)
        self.campo.focus_set()

    def _anotar(self, quien: str, texto: str, etiqueta: str):
        volcar_lineas(self.registro, [(f"{quien}\n", etiqueta), (texto + "\n", "")], borrar=False)

    def hablar_ahora(self):
        if self.escuchando:
            return
        self.escuchando = True
        self.boton_mic.cambiar_tono("peligro")
        self.estado.config(text="🎤 Escuchando… habla ahora", fg=ACENTO)
        escuchar_async(self, self._recibir, self._fallo_micro)

    def _terminar_escucha(self):
        self.escuchando = False
        self.boton_mic.cambiar_tono("primario")

    def _recibir(self, texto):
        self._terminar_escucha()
        self.estado.config(text="", fg=TENUE)
        self.atender(texto)

    def _fallo_micro(self, mensaje):
        self._terminar_escucha()
        self.estado.config(text=mensaje, fg=MAL.texto)

    def enviar(self):
        texto = self.texto_comando.get().strip()
        if texto:
            self.texto_comando.set("")
            self.atender(texto)

    def atender(self, texto: str):
        self._anotar("Tú", texto, "tu")
        respuesta = asistente.procesar(texto)
        if respuesta.tipo == "confirmar_borrado":
            if messagebox.askyesno("Eliminar todas", "¿Deseas eliminar todas las reglas?"):
                logica.vaciar_reglas()
                respuesta = asistente.Respuesta("lista", "Listo, borré todas las reglas.", "Listo, borré todas las reglas.")
            else:
                respuesta = asistente.Respuesta("lista", "De acuerdo, no borré nada.", "De acuerdo, no borré nada.")
        self._anotar("Sistema", respuesta.texto, "sistema")
        if self.responder_en_voz.get():
            try:
                voz.hablar(respuesta.voz)
            except voz.ErrorVoz as fallo:
                self.estado.config(text=str(fallo), fg=MAL.texto)


# ───────────── ventana principal ─────────────

class Ventana(tk.Tk):
    PESTANAS = (
        ("agregar", "Agregar", PaginaAgregar),
        ("reglas", "Reglas", PaginaReglas),
        ("arbol", "Árbol Semántico", PaginaTableau),
        ("adelante", "Hacia adelante", PaginaAdelante),
        ("atras", "Hacia atrás", PaginaAtras),
        ("voz", "Voz", PaginaVoz),
    )

    def __init__(self):
        super().__init__()
        self.title("Diccionario de Proposiciones - Tableau Semántico")
        self.geometry("1280x800")
        self.minsize(1180, 600)
        self["bg"] = FONDO

        aplicar_tema_ttk(self)
        self.option_add("*highlightBackground", LINEA)  # bordes de foco por defecto de Tk
        self.option_add("*highlightColor", LINEA)
        logica.leer_de_disco()

        barra = tk.Frame(self, bg=CABECERA)
        barra.pack(fill=tk.X)
        rotular(barra, "Diccionario de Proposiciones Lógicas", 12, True, color="#FFFFFF",
                fondo=CABECERA).pack(side="left", padx=(28, 24), pady=14)

        zona = tk.Frame(self, bg=FONDO)
        zona.pack(fill="both", expand=True)

        self.paginas: dict[str, Pagina] = {}
        self.botones: dict[str, Boton] = {}
        self.actual: Pagina | None = None
        for clave, titulo, clase in reversed(self.PESTANAS):  # pack a la derecha: se invierte el orden
            self.paginas[clave] = clase(zona)
            boton = Boton(barra, titulo, lambda c=clave: self.ir_a(c), tono="pestana", alto=34)
            boton.pack(side="right", padx=(4, 16) if clave == self.PESTANAS[-1][0] else 4, pady=11)
            self.botones[clave] = boton

        self.ir_a("arbol")

    def ir_a(self, clave):
        if self.actual is not None:
            self.actual.pack_forget()
        self.actual = self.paginas[clave]
        self.actual.pack(fill="both", expand=True)
        for k, boton in self.botones.items():
            boton.cambiar_tono("pestana_activa" if k == clave else "pestana")
        self.actual.al_abrir()


if __name__ == "__main__":
    Ventana().mainloop()
