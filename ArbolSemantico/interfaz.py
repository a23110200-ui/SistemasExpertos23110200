from __future__ import annotations

import sys

try:
    import tkinter as tk
    from tkinter import font as tkfont
    from tkinter import messagebox, ttk
except ImportError:
    print("Esta instalación de Python no incluye tkinter.")
    sys.exit(1)

import proposiciones as logica

sys.setrecursionlimit(10000)  # el layout del árbol es recursivo

FUENTE = "Segoe UI"
MONO = "Consolas"

BG = "#0F172A"
BARRA = "#1E293B"
BARRA_APP = "#020617"  # barra superior
TARJETA = "#1E293B"
BORDE = "#334155"
TEXTO = "#E2E8F0"
SUAVE = "#94A3B8"
ARISTA = "#475569"
CAMPO = "#0F172A"      # fondo de los cuadros de texto
HERR = "#273449"       # barra de herramientas del árbol

SAT_FONDO, SAT_BORDE, SAT_TEXTO = "#064E3B", "#10B981", "#6EE7B7"
INSAT_FONDO, INSAT_BORDE, INSAT_TEXTO = "#450A0A", "#EF4444", "#FCA5A5"
VAR_FONDO, VAR_BORDE, VAR_TEXTO = "#1E1B4B", "#818CF8", "#C7D2FE"
REGLA_FONDO, REGLA_BORDE, REGLA_TEXTO = "#082F49", "#38BDF8", "#BAE6FD"

EJEMPLO = (
    "Si es de día, entonces voy a trabajar\n"
    "Si llueve, entonces no voy a trabajar\n"
    "Es de día"
)

ESTILOS = {
    "primario": ("#334155", "#475569", "#E2E8F0"),
    "peligro": ("#4C1D1D", "#6B2525", "#FCA5A5"),
    "pestana": (BARRA_APP, "#1E293B", "#94A3B8"),
    "pestana_activa": ("#3B82F6", "#3B82F6", "#FFFFFF"),
}


def tema_ttk(root):
    """Los widgets ttk ignoran los colores normales; hay que darles estilo aparte."""
    st = ttk.Style(root)
    st.theme_use("clam")
    for orient in ("Vertical", "Horizontal"):
        st.configure(f"{orient}.TScrollbar", background="#475569", troughcolor=BG, bordercolor=BG,
                     lightcolor="#475569", darkcolor="#475569", arrowcolor=TEXTO)
        st.map(f"{orient}.TScrollbar", background=[("active", "#64748B")])
    st.configure("TCheckbutton", background=TARJETA, foreground=TEXTO, focuscolor=TARJETA)
    st.map("TCheckbutton", background=[("active", TARJETA)], foreground=[("active", TEXTO)],
           indicatorcolor=[("selected", "#3B82F6"), ("!selected", CAMPO)])


def rect_redondeado(canvas, x1, y1, x2, y2, r, **opciones):
    puntos = [
        x1 + r, y1, x2 - r, y1, x2, y1, x2, y1 + r,
        x2, y2 - r, x2, y2, x2 - r, y2, x1 + r, y2,
        x1, y2, x1, y2 - r, x1, y1 + r, x1, y1,
    ]
    return canvas.create_polygon(puntos, smooth=True, **opciones)


class BotonRedondeado(tk.Canvas):
    def __init__(self, master, texto, comando=None, estilo="primario",
                 ancho=None, alto=32, fuente=None):
        self._fuente = fuente or (FUENTE, 9, "bold")
        ancho = ancho or tkfont.Font(font=self._fuente).measure(texto) + 24
        super().__init__(
            master, width=ancho, height=alto, bg=master.cget("bg"),
            highlightthickness=0, bd=0, cursor="hand2" if comando else "arrow",
        )
        self._ancho, self._alto = ancho, alto
        self._texto = texto
        self._comando = comando
        self._estilo = estilo
        self._sobre = False
        self.bind("<Enter>", self._entrar)
        self.bind("<Leave>", self._salir)
        self.bind("<ButtonRelease-1>", self._soltar)
        self._dibujar()

    def set_estilo(self, estilo):
        self._estilo = estilo
        self._dibujar()

    def _dibujar(self):
        fondo, hover, texto = ESTILOS.get(self._estilo, ESTILOS["primario"])
        color = hover if (self._sobre and self._comando) else fondo
        self.delete("all")
        rect_redondeado(self, 1, 1, self._ancho - 1, self._alto - 1, self._alto // 2,
                        fill=color, outline=color)
        self.create_text(self._ancho / 2, self._alto / 2, text=self._texto,
                         fill=texto, font=self._fuente)

    def _entrar(self, _):
        self._sobre = True
        self._dibujar()

    def _salir(self, _):
        self._sobre = False
        self._dibujar()

    def _soltar(self, e):
        if self._comando and 0 <= e.x <= self._ancho and 0 <= e.y <= self._alto:
            self._comando()


def tarjeta(master, **pack):
    marco = tk.Frame(master, bg=TARJETA, highlightthickness=1, highlightbackground=BORDE)
    marco.pack(**pack)
    return marco


def texto_atomos(ids=None) -> str:
    _, letra_a_texto = logica.mapeo_global(ids)
    return "\n".join(f"  {l} = {t}" for l, t in letra_a_texto.items()) or "  (sin átomos)"


def texto_reglas(ids=None) -> str:
    return "\n".join(f"  {r}: {f}" for r, f, _ in logica.lineas_reglas(ids)) or "  (sin reglas)"


# ───────────────────────── Pestaña: Agregar ─────────────────────────

class VistaAgregar(tk.Frame):
    def __init__(self, master, app):
        super().__init__(master, bg=BG)
        self.app = app
        entrada = tarjeta(self, fill="x", padx=28, pady=(24, 12))
        tk.Label(entrada, text="Agregar Reglas y Hechos", font=(FUENTE, 14, "bold"),
                 bg=TARJETA, fg=TEXTO).pack(anchor="w", padx=22, pady=(18, 2))
        tk.Label(entrada, text="Escribe una regla o hecho por línea. Conectores: y, o, no, si...entonces, si y solo si",
                 font=(FUENTE, 10), bg=TARJETA, fg=SUAVE).pack(anchor="w", padx=22, pady=(0, 10))

        self.entrada = tk.Text(
            entrada, height=5, wrap="word", font=(FUENTE, 11), bg=CAMPO,
            fg=TEXTO, insertbackground=TEXTO, relief="flat", padx=12, pady=10,
            highlightthickness=1, highlightbackground=BORDE, highlightcolor="#3B82F6",
        )
        self.entrada.pack(fill="x", padx=22, pady=(0, 12))
        self.entrada.bind("<Control-Return>", self.guardar)

        fila = tk.Frame(entrada, bg=TARJETA)
        fila.pack(fill="x", padx=22, pady=(0, 18))
        BotonRedondeado(fila, "Guardar Reglas", self.guardar).pack(side="left")
        BotonRedondeado(fila, "Cargar ejemplo", self.cargar_ejemplo).pack(side="left", padx=8)

        detalle = tarjeta(self, fill="both", expand=True, padx=28, pady=(0, 24))
        tk.Label(detalle, text="Resultado del Procesamiento", font=(FUENTE, 11, "bold"),
                 bg=TARJETA, fg=TEXTO).pack(anchor="w", padx=22, pady=(14, 6))
        self.salida = tk.Text(detalle, wrap="word", font=(MONO, 10), bg=TARJETA,
                              fg=TEXTO, relief="flat", state="disabled")
        self.salida.pack(fill="both", expand=True, padx=22, pady=(0, 14))

    def al_mostrar(self):
        self.entrada.focus_set()

    def cargar_ejemplo(self):
        self.entrada.delete("1.0", "end")
        self.entrada.insert("1.0", EJEMPLO)

    def guardar(self, _=None):
        lineas = [l.strip() for l in self.entrada.get("1.0", "end").splitlines() if l.strip()]
        if not lineas:
            return "break"
        guardadas, avisos = 0, []
        for linea in lineas:
            res = logica.registrar_texto(linea)
            if res:
                guardadas += 1
                avisos += [f"  · «{linea}»: {a}" for a in res["analisis"]["advertencias"]]
            else:
                avisos.append(f"  · «{linea}»: no se encontró ninguna proposición.")
        self.entrada.delete("1.0", "end")

        texto = f"Se procesaron {len(lineas)} línea(s). Reglas registradas: {guardadas}.\n"
        if avisos:
            texto += "\nAvisos:\n" + "\n".join(avisos) + "\n"
        texto += f"\nTabla de átomos:\n{texto_atomos()}\n\nReglas:\n{texto_reglas()}\n"
        texto += "\nVe a la pestaña 'Árbol Semántico' para ver el tableau."

        self.salida.config(state="normal")
        self.salida.delete("1.0", "end")
        self.salida.insert("1.0", texto)
        self.salida.config(state="disabled")
        return "break"


# ───────────────────────── Pestaña: Reglas ─────────────────────────

class VistaProposiciones(tk.Frame):
    def __init__(self, master, app):
        super().__init__(master, bg=BG)
        self.app = app

        cabecera = tk.Frame(self, bg=BG)
        cabecera.pack(fill="x", padx=28, pady=(24, 10))
        tk.Label(cabecera, text="Reglas Almacenadas", font=(FUENTE, 14, "bold"), bg=BG, fg=TEXTO).pack(side="left")
        BotonRedondeado(cabecera, "Eliminar todas", self.eliminar_todas, estilo="peligro", alto=28).pack(side="right")

        self.lbl_atomos = tk.Label(self, text="", font=(MONO, 10), bg=BG, fg=TEXTO, justify="left", anchor="w")
        self.lbl_atomos.pack(fill="x", padx=28, pady=(0, 8))

        marco = tarjeta(self, fill="both", expand=True, padx=28, pady=(0, 24))
        self.canvas = tk.Canvas(marco, bg=TARJETA, highlightthickness=0)
        barra = ttk.Scrollbar(marco, orient="vertical", command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=barra.set)
        barra.pack(side="right", fill="y")
        self.canvas.pack(side="left", fill="both", expand=True)

        self.tabla = tk.Frame(self.canvas, bg=TARJETA)
        ventana = self.canvas.create_window((0, 0), window=self.tabla, anchor="nw")
        self.canvas.bind("<Configure>", lambda e: self.canvas.itemconfigure(ventana, width=e.width))
        self.tabla.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))

    def al_mostrar(self):
        for w in self.tabla.winfo_children():
            w.destroy()

        if not logica.reglas:
            self.lbl_atomos.config(text="")
            tk.Label(self.tabla, text="No hay reglas almacenadas.", font=(FUENTE, 11), bg=TARJETA, fg=SUAVE, pady=30).pack()
            return

        self.lbl_atomos.config(text="Átomos:\n" + texto_atomos())

        for (rot, formula, original), id_r in zip(logica.lineas_reglas(), list(logica.reglas)):
            fila = tk.Frame(self.tabla, bg=TARJETA, highlightthickness=1, highlightbackground=BORDE)
            fila.pack(fill="x", padx=16, pady=8)

            info = f"{rot}:  {formula}\nOriginal: {original}"
            tk.Label(fila, text=info, font=(FUENTE, 10, "bold"), bg=TARJETA, fg=TEXTO, justify="left", anchor="w").pack(side="left", padx=12, pady=10)

            BotonRedondeado(fila, "Eliminar", lambda i=id_r: self.eliminar(i), estilo="peligro", alto=28).pack(side="right", padx=12, pady=10)

    def eliminar(self, id_r):
        if messagebox.askyesno("Eliminar Regla", f"¿Deseas eliminar la regla {logica.rotulo(id_r)}?"):
            logica.eliminar_regla(id_r)
            self.al_mostrar()

    def eliminar_todas(self):
        if logica.reglas and messagebox.askyesno("Eliminar todas", "¿Deseas eliminar todas las reglas?"):
            logica.eliminar_todas()
            self.al_mostrar()


# ───────────────────────── Pestaña: Árbol (tableau) ─────────────────────────

class VistaArbol(tk.Frame):
    BASE_V = 56      # separación vertical entre filas
    BASE_ALTO = 30   # alto de cada caja
    BASE_PAD = 12    # margen interno horizontal de las cajas
    BASE_GAP = 26    # hueco entre ramas vecinas

    def __init__(self, master, app):
        super().__init__(master, bg=BG)
        self.app = app
        self.zoom_level = 1.0
        self.reglas_seleccionadas = {}
        self.tableau = None
        self.paso = 0            # hasta qué paso se muestra el árbol
        self._fuentes = {}
        self._ancho_previo = 0

        # título arriba; los botones de paso y zoom van sobre el árbol
        titulo = tk.Frame(self, bg=BG)
        titulo.pack(fill="x", padx=28, pady=(16, 6))
        tk.Label(titulo, text="Tableau Semántico", font=(FUENTE, 13, "bold"), bg=BG, fg=TEXTO).pack(side="left")
        tk.Label(titulo, text="Arrastra para moverte · Ctrl + rueda = zoom", font=(FUENTE, 9),
                 bg=BG, fg=SUAVE).pack(side="right")

        # checkboxes de reglas
        self.panel_reglas = tarjeta(self, fill="x", padx=28, pady=(2, 6))
        self.f_checks = tk.Frame(self.panel_reglas, bg=TARJETA)
        self.f_checks.pack(fill="x", padx=12, pady=6)

        cuerpo = tk.Frame(self, bg=BG)
        cuerpo.pack(fill="both", expand=True, padx=28, pady=(0, 16))

        # panel de información (átomos, reglas, resultado, pasos)
        lado = tk.Frame(cuerpo, bg=TARJETA, highlightthickness=1, highlightbackground=BORDE, width=340)
        lado.pack(side="left", fill="y", padx=(0, 10))
        lado.pack_propagate(False)
        self.info = tk.Text(lado, wrap="word", font=(MONO, 9), bg=TARJETA, fg=TEXTO, relief="flat",
                            state="disabled", padx=10, pady=8, cursor="arrow")
        sb = ttk.Scrollbar(lado, orient="vertical", command=self.info.yview)
        self.info.configure(yscrollcommand=sb.set)
        sb.pack(side="right", fill="y")
        self.info.pack(side="left", fill="both", expand=True)
        self.info.tag_configure("h", font=(FUENTE, 10, "bold"), spacing1=10, spacing3=2)
        self.info.tag_configure("ok", foreground=SAT_TEXTO, font=(MONO, 9, "bold"))
        self.info.tag_configure("mal", foreground=INSAT_TEXTO, font=(MONO, 9, "bold"))
        self.info.tag_configure("suave", foreground=SUAVE)
        self.info.tag_configure("actual", background="#334155")

        # canvas del árbol
        marco = tk.Frame(cuerpo, bg=TARJETA, highlightthickness=1, highlightbackground=BORDE)
        marco.pack(side="left", fill="both", expand=True)
        marco.rowconfigure(1, weight=1)
        marco.columnconfigure(0, weight=1)

        herr = tk.Frame(marco, bg=HERR)
        herr.grid(row=0, column=0, columnspan=2, sticky="ew")
        BotonRedondeado(herr, "◀ Paso", lambda: self.mover_paso(-1), alto=26).pack(side="left", padx=(10, 4), pady=6)
        self.lbl_paso = tk.Label(herr, text="", font=(FUENTE, 9, "bold"), bg=HERR, fg=TEXTO, width=12)
        self.lbl_paso.pack(side="left")
        BotonRedondeado(herr, "Paso ▶", lambda: self.mover_paso(1), alto=26).pack(side="left", padx=4)
        BotonRedondeado(herr, "Árbol completo", self.ver_completo, alto=26).pack(side="left", padx=4)
        BotonRedondeado(herr, "Zoom +", lambda: self.cambiar_zoom(1.2), alto=26).pack(side="right", padx=(4, 10))
        BotonRedondeado(herr, "Zoom -", lambda: self.cambiar_zoom(0.8), alto=26).pack(side="right", padx=4)
        BotonRedondeado(herr, "Ajustar", self.ajustar_a_pantalla, alto=26).pack(side="right", padx=4)

        self.canvas = tk.Canvas(marco, bg=TARJETA, highlightthickness=0)
        sy = ttk.Scrollbar(marco, orient="vertical", command=self.canvas.yview)
        sx = ttk.Scrollbar(marco, orient="horizontal", command=self.canvas.xview)
        self.canvas.configure(xscrollcommand=sx.set, yscrollcommand=sy.set)
        self.canvas.grid(row=1, column=0, sticky="nsew")
        sy.grid(row=1, column=1, sticky="ns")
        sx.grid(row=2, column=0, sticky="ew")

        # arrastrar para moverse, rueda para scroll, Ctrl+rueda para zoom
        self.canvas.bind("<ButtonPress-1>", lambda e: self.canvas.scan_mark(e.x, e.y))
        self.canvas.bind("<B1-Motion>", lambda e: self.canvas.scan_dragto(e.x, e.y, gain=1))
        self.canvas.bind("<MouseWheel>", lambda e: self.canvas.yview_scroll(-1 if e.delta > 0 else 1, "units"))
        self.canvas.bind("<Shift-MouseWheel>", lambda e: self.canvas.xview_scroll(-1 if e.delta > 0 else 1, "units"))
        self.canvas.bind("<Control-MouseWheel>", lambda e: self.cambiar_zoom(1.15 if e.delta > 0 else 0.85))
        self.canvas.bind("<Configure>", self._al_redimensionar)

    # --- controles ---
    def _al_redimensionar(self, e):
        if e.width != self._ancho_previo:  # solo si cambió el ancho (para recentrar)
            self._ancho_previo = e.width
            self.after_idle(self.dibujar)

    def cambiar_zoom(self, factor):
        self.zoom_level = max(0.2, min(3.0, self.zoom_level * factor))
        self.dibujar()

    def mover_paso(self, delta):
        if self.tableau is None:
            return
        self.paso = max(0, min(self.tableau.total_pasos, self.paso + delta))
        self.refrescar_info()
        self.dibujar()

    def ver_completo(self):
        if self.tableau is not None:
            self.paso = self.tableau.total_pasos
            self.refrescar_info()
            self.dibujar()

    def al_mostrar(self):
        for w in self.f_checks.winfo_children():
            w.destroy()

        tk.Label(self.f_checks, text="Reglas a incluir:", font=(FUENTE, 9, "bold"),
                 bg=TARJETA, fg=TEXTO).pack(side="left", padx=(0, 10))

        self.reglas_seleccionadas.clear()

        if not logica.reglas:
            tk.Label(self.f_checks, text="(No hay reglas guardadas)", font=(FUENTE, 9),
                     bg=TARJETA, fg=SUAVE).pack(side="left")
            self.recalcular()
            return

        tk.Button(self.f_checks, text="Todas", font=(FUENTE, 8), command=self._marcar_todas,
                  bg="#334155", fg=TEXTO, activebackground="#475569", activeforeground=TEXTO,
                  relief="flat", bd=0, padx=8).pack(side="left", padx=4)

        for (rot, formula, _), id_r in zip(logica.lineas_reglas(), list(logica.reglas)):
            var = tk.BooleanVar(value=True)
            self.reglas_seleccionadas[id_r] = var
            ttk.Checkbutton(self.f_checks, text=f"{rot} ({formula})", variable=var,
                            command=self.recalcular).pack(side="left", padx=6)
        self.recalcular()

    def _marcar_todas(self):
        nuevo = not all(v.get() for v in self.reglas_seleccionadas.values())
        for v in self.reglas_seleccionadas.values():
            v.set(nuevo)
        self.recalcular()

    def _ids_activas(self):
        return [i for i, v in self.reglas_seleccionadas.items() if v.get()]

    def recalcular(self):
        self.tableau = logica.construir_tableau(self._ids_activas())
        self.paso = self.tableau.total_pasos if self.tableau else 0
        self.refrescar_info()
        self.dibujar()

    def ajustar_a_pantalla(self):
        if self.tableau is None:
            return
        cw = max(self.canvas.winfo_width(), 400)
        ch = max(self.canvas.winfo_height(), 300)
        L = self._layout(1.0)
        z = max(0.2, min(1.5, (cw - 60) / L["ancho"], (ch - 60) / L["alto"]))
        for _ in range(12):  # la fuente tiene tamaño mínimo, así que se afina hasta que quepa
            L = self._layout(z)
            if (L["ancho"] <= cw - 60 and L["alto"] <= ch - 60) or z <= 0.2:
                break
            z = max(0.2, z * 0.9)
        while z < 1.5:  # y si sobra espacio, se agranda lo que se pueda
            L = self._layout(z * 1.06)
            if L["ancho"] > cw - 60 or L["alto"] > ch - 60:
                break
            z *= 1.06
        self.zoom_level = z
        self.dibujar()
        self.canvas.xview_moveto(0)
        self.canvas.yview_moveto(0)

    # --- panel de información ---
    def refrescar_info(self):
        t = self.tableau
        partes = []  # (texto, tag)

        if t is None:
            self.lbl_paso.config(text="")
            partes.append(("Selecciona al menos una regla para construir el tableau.", "suave"))
        else:
            ids = self._ids_activas()
            self.lbl_paso.config(text=f"Paso {self.paso} / {t.total_pasos}")

            partes += [("Tabla de átomos\n", "h"), (texto_atomos(ids) + "\n", "")]
            partes += [("Reglas (todas verdaderas)\n", "h"), (texto_reglas(ids) + "\n", "")]

            partes.append(("Resultado\n", "h"))
            if t.truncado:
                partes.append(("El árbol es demasiado grande y se cortó; el resultado no es concluyente.\n", "mal"))
            elif self.paso < t.total_pasos:
                partes.append(("(construcción en curso; avanza hasta el último paso)\n", "suave"))
            else:
                r = t.resumen()
                partes.append((f"Ramas: {len(r['abiertas']) + r['n_cerradas']}  "
                               f"(✕ cerradas: {r['n_cerradas']}, ○ abiertas: {len(r['abiertas'])})\n", ""))
                if r["consistente"]:
                    partes.append(("La base de conocimiento es CONSISTENTE: hay al menos una rama abierta.\n", "ok"))
                    partes.append(("Condiciones en las que todas las reglas se cumplen:\n", ""))
                    for i, h in enumerate(r["abiertas"], start=1):
                        partes.append((f"  Rama {i}: {self._asignacion(h)}\n", "ok"))
                else:
                    partes.append(("La base de conocimiento es INCONSISTENTE: todas las ramas se cierran; "
                                   "ninguna asignación hace verdaderas todas las reglas.\n", "mal"))

            partes.append(("Pasos\n", "h"))
            if not t.pasos:
                partes.append(("  (no hubo nada que desarrollar)\n", "suave"))
            for n, nodo, regla in t.pasos:
                nombre = f"{nodo.rotulo}: " if nodo.rotulo else ""
                linea = f"  {n}. {nombre}{t.texto(nodo)}  [{regla}]\n"
                partes.append((linea, "actual" if n == self.paso else ""))
            partes.append(("\n✓n = fórmula ya aplicada en el paso n\n✕ = rama cerrada (átomo y su negación)\n○ = rama abierta", "suave"))

        self.info.config(state="normal")
        self.info.delete("1.0", "end")
        for texto, tag in partes:
            self.info.insert("end", texto, tag) if tag else self.info.insert("end", texto)
        self.info.config(state="disabled")

    def _asignacion(self, hoja) -> str:
        valores, libres = self.tableau.modelo(hoja)
        items = [f"{l} = {'V' if v else 'F'}" for l, v in valores.items()]
        items += [f"{l} = libre" for l in libres]
        return ", ".join(items)

    # --- dibujo ---
    def _fuente(self, zoom, tam, negrita=False):
        clave = (max(5, int(round(tam * 1.33 * zoom))), negrita)  # en píxeles, para que escale parejo
        if clave not in self._fuentes:
            self._fuentes[clave] = tkfont.Font(family=FUENTE, size=-clave[0], weight="bold" if negrita else "normal")
        return self._fuentes[clave]

    def _etiqueta(self, nodo) -> str:
        t = self.tableau
        s = t.texto(nodo)
        if nodo.rotulo:
            s = f"{nodo.rotulo}: {s}"
        if nodo.aplicado is not None and nodo.aplicado <= self.paso:
            s += f"  ✓{nodo.aplicado}"
        return s

    def _marca(self, hoja, estado):
        """Texto de la cajita bajo una hoja: ✕ cerrada, ○ abierta (solo al final)."""
        t = self.tableau
        if estado == "cerrada":
            letra = t.letras[hoja.conflicto]
            return [f"✕  {letra} y ¬{letra}"]
        if estado == "abierta":
            asign = self._asignacion(hoja).split(", ")
            lineas = [", ".join(asign[i:i + 3]) for i in range(0, len(asign), 3)]
            return ["○ abierta"] + lineas
        return None

    def _layout(self, zoom):
        t, k = self.tableau, self.paso
        f_nodo = self._fuente(zoom, 10)
        f_marca = self._fuente(zoom, 9, True)
        alto, V = self.BASE_ALTO * zoom, self.BASE_V * zoom
        pad, gap = self.BASE_PAD * zoom, self.BASE_GAP * zoom
        linea_h = f_marca.metrics("linespace")

        def visibles(n):
            return [h for h in n.hijos if h.paso <= k]

        orden, pila = [], [t.raiz]  # preorden
        while pila:
            n = pila.pop()
            orden.append(n)
            pila.extend(reversed(visibles(n)))

        # estado de cada nodo visible: cerrada / abierta / pendiente
        estado = {}
        final = k >= t.total_pasos and not t.truncado
        for n in reversed(orden):
            hs = visibles(n)
            if not hs:
                estado[n.id] = "cerrada" if n.cierre is not None else ("abierta" if final else "pendiente")
            else:
                est = [estado[h.id] for h in hs]
                estado[n.id] = ("cerrada" if all(e == "cerrada" for e in est)
                                else "abierta" if "abierta" in est else "pendiente")

        info, ancho_max = {}, 0
        for n in orden:
            texto = self._etiqueta(n)
            w = f_nodo.measure(texto) + 2 * pad
            marca = None if visibles(n) else self._marca(n, estado[n.id])
            wm = (max(f_marca.measure(l) for l in marca) + 2 * pad) if marca else 0
            info[n.id] = {"nodo": n, "texto": texto, "w": w, "marca": marca, "wm": wm}
            ancho_max = max(ancho_max, w, wm)
        slot = ancho_max + gap

        cont = [0]
        def colocar(n, nivel):
            hs = visibles(n)
            if not hs:
                x = cont[0] * slot + slot / 2
                cont[0] += 1
            else:
                xs = [colocar(h, nivel + 1) for h in hs]
                x = (xs[0] + xs[-1]) / 2
            info[n.id]["x"] = x
            info[n.id]["y"] = nivel * V + alto / 2
            return x
        colocar(t.raiz, 0)

        alto_total = 0
        for d in info.values():
            fondo = d["y"] + alto / 2
            if d["marca"]:
                fondo += V / 2 + len(d["marca"]) * linea_h + 12 * zoom
            alto_total = max(alto_total, fondo)

        return {"info": info, "estado": estado, "visibles": visibles, "orden": orden,
                "ancho": max(cont[0] * slot, 1), "alto": max(alto_total, 1),
                "alto_caja": alto, "V": V, "linea_h": linea_h, "f_nodo": f_nodo, "f_marca": f_marca}

    def dibujar(self, *_):
        c = self.canvas
        c.delete("all")
        t = self.tableau
        if t is None:
            c.create_text(30, 30, anchor="nw", fill=SUAVE, font=(FUENTE, 11),
                          text="Agrega reglas y selecciona al menos una para ver su tableau.")
            c.configure(scrollregion=(0, 0, 1, 1))
            return

        z = self.zoom_level
        L = self._layout(z)
        info, estado = L["info"], L["estado"]
        alto, V = L["alto_caja"], L["V"]
        ox = max(30.0, (max(c.winfo_width(), 1) - L["ancho"]) / 2)
        oy = 24 * z
        colores = {"cerrada": INSAT_BORDE, "abierta": SAT_BORDE, "pendiente": ARISTA}
        grosor = max(1, int(2 * z))

        # aristas
        for n in L["orden"]:
            p = info[n.id]
            for h in L["visibles"](n):
                d = info[h.id]
                c.create_line(ox + p["x"], oy + p["y"] + alto / 2, ox + d["x"], oy + d["y"] - alto / 2,
                              fill=colores[estado[h.id]], width=grosor)

        # cajas de las fórmulas
        radio = max(3, int(10 * z))
        for n in L["orden"]:
            d = info[n.id]
            x, y, w = ox + d["x"], oy + d["y"], d["w"]
            if n.rotulo:
                fondo, texto = REGLA_FONDO, REGLA_TEXTO
            else:
                fondo, texto = VAR_FONDO, VAR_TEXTO
            borde = {"cerrada": INSAT_BORDE, "abierta": SAT_BORDE}.get(estado[n.id], VAR_BORDE if not n.rotulo else REGLA_BORDE)
            rect_redondeado(c, x - w / 2, y - alto / 2, x + w / 2, y + alto / 2, radio,
                            fill=fondo, outline=borde, width=max(1, int(1.5 * z)))
            c.create_text(x, y, text=d["texto"], fill=texto, font=L["f_nodo"])

            # cajita de ✕ / ○ bajo la hoja
            if d["marca"]:
                cerrada = estado[n.id] == "cerrada"
                f2, b2, t2 = ((INSAT_FONDO, INSAT_BORDE, INSAT_TEXTO) if cerrada
                              else (SAT_FONDO, SAT_BORDE, SAT_TEXTO))
                alto_m = len(d["marca"]) * L["linea_h"] + 12 * z
                top = y + alto / 2 + V / 2
                c.create_line(x, y + alto / 2, x, top, fill=b2, width=grosor, dash=(4, 3))
                rect_redondeado(c, x - d["wm"] / 2, top, x + d["wm"] / 2, top + alto_m, radio,
                                fill=f2, outline=b2, width=max(1, int(2 * z)))
                c.create_text(x, top + alto_m / 2, text="\n".join(d["marca"]), fill=t2,
                              font=L["f_marca"], justify="center")

        c.configure(scrollregion=(0, 0, max(ox + L["ancho"] + 30, c.winfo_width()), oy + L["alto"] + 40 * z))


# ───────────────────────── Ventana principal ─────────────────────────

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Diccionario de Proposiciones - Tableau Semántico")
        self.geometry("1200x780")
        self.minsize(900, 560)
        self.configure(bg=BG)

        tema_ttk(self)
        self.option_add("*highlightBackground", BORDE)  # bordes de foco por defecto de Tk
        self.option_add("*highlightColor", BORDE)
        logica.cargar_json()

        barra = tk.Frame(self, bg=BARRA_APP)
        barra.pack(fill="x")
        tk.Label(barra, text="Diccionario de Proposiciones Lógicas", font=(FUENTE, 12, "bold"),
                 bg=BARRA_APP, fg="#FFFFFF").pack(side="left", padx=(28, 24), pady=14)

        self.contenedor = tk.Frame(self, bg=BG)
        self.contenedor.pack(fill="both", expand=True)

        self.vistas = {
            "agregar": VistaAgregar(self.contenedor, self),
            "proposiciones": VistaProposiciones(self.contenedor, self),
            "arbol": VistaArbol(self.contenedor, self),
        }
        self.vista_actual = None
        self.pestanas = {}
        for clave, titulo in (("arbol", "Árbol Semántico"),
                              ("proposiciones", "Reglas"),
                              ("agregar", "Agregar")):
            boton = BotonRedondeado(barra, titulo, lambda k=clave: self.mostrar(k),
                                    estilo="pestana", alto=34)
            boton.pack(side="right", padx=(4, 16) if clave == "arbol" else 4, pady=11)
            self.pestanas[clave] = boton

        self.mostrar("arbol")

    def mostrar(self, nombre):
        if self.vista_actual is not None:
            self.vista_actual.pack_forget()
        self.vista_actual = self.vistas[nombre]
        self.vista_actual.pack(fill="both", expand=True)
        for clave, boton in self.pestanas.items():
            boton.set_estilo("pestana_activa" if clave == nombre else "pestana")
        self.vista_actual.al_mostrar()


if __name__ == "__main__":
    App().mainloop()
