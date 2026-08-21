"""
═══════════════════════════════════════════════════════════════════════
  SIMULADOR DE CAMPO MAGNÉTICO H
  Aplicación académica para análisis de intensidad de campo magnético
  en configuraciones de conductores paralelos y geometrías especiales.

  Autor : Miguel Angel
  Versión: 4.1 (corrección de escala geométrica sobre la 4.0)
  Python : 3.8+
  Deps   : matplotlib, numpy (pip install matplotlib numpy)
═══════════════════════════════════════════════════════════════════════
"""

import math
import tkinter as tk
from tkinter import ttk, messagebox
import numpy as np
import matplotlib
matplotlib.use("TkAgg")
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyArrowPatch


# ─────────────────────────────────────────────────────────────────────────────
# PALETA DE COLORES – TEMA OSCURO PROFESIONAL
# ─────────────────────────────────────────────────────────────────────────────
COLORS = {
    "bg_dark":     "#0f1117",   # fondo principal
    "bg_panel":    "#1a1d27",   # paneles / frames
    "bg_card":     "#21253a",   # tarjetas
    "bg_entry":    "#2a2e42",   # campos de entrada
    "accent":      "#c8512a",   # acento naranja (idéntico al proyecto académico del usuario)
    "accent_light":"#e06a40",
    "accent_dim":  "#7a3119",
    "teal":        "#2dd4bf",
    "blue":        "#60a5fa",
    "green":       "#4ade80",
    "yellow":      "#facc15",
    "purple":      "#a78bfa",
    "text_primary":"#e8e9f0",
    "text_secondary":"#9299b8",
    "text_muted":  "#5a6080",
    "border":      "#2e3250",
    "border_focus":"#c8512a",
    # colores de vectores en gráficas
    "vec_H1":      "#60a5fa",   # azul
    "vec_H2":      "#4ade80",   # verde
    "vec_H3":      "#a78bfa",   # púrpura
    "vec_Hp":      "#c8512a",   # acento – resultante
    "conductor":   "#facc15",   # amarillo – conductor
    "point":       "#2dd4bf",   # teal – punto de evaluación
}

FONT_TITLE  = ("Segoe UI", 20, "bold")
FONT_HEADER = ("Segoe UI", 12, "bold")
FONT_BODY   = ("Segoe UI", 10)
FONT_SMALL  = ("Segoe UI", 9)
FONT_CODE   = ("Courier New", 9)
FONT_MONO   = ("Courier New", 10)


# ─────────────────────────────────────────────────────────────────────────────
# MÓDULO DE CÁLCULO – lógica desacoplada de la UI
# ─────────────────────────────────────────────────────────────────────────────

class MagneticFieldCalculator:
    """Cálculos de intensidad de campo magnético H para tres geometrías."""

    # Corrientes fijas según el enunciado del problema
    I1, I2, I3 = 1.0, 2.0, 3.0  # A

    # Coordenadas de los conductores en función de 'a' = LADO del cuadrado.
    # Los conductores están en 3 de los 4 vértices de un cuadrado de lado 'a'
    # centrado en el origen, por lo que cada vértice queda a ±a/2 del centro:
    # C1 = ( a/2,  a/2)  C2 = (-a/2,  a/2)  C3 = (-a/2, -a/2)
    CONDUCTOR_COORDS = [(0.5, 0.5), (-0.5, 0.5), (-0.5, -0.5)]

    # Coordenadas de los puntos de evaluación (mismo sistema, en función de 'a'):
    # P1 = centro del cuadrado, P2 = punto medio del lado inferior (entre C3 y
    # el vértice inferior derecho no ocupado), P3 = ese vértice inferior derecho.
    POINT_COORDS = {"P1": (0, 0), "P2": (0, -0.5), "P3": (0.5, -0.5)}

    @staticmethod
    def _H_magnitude(I: float, r: float) -> float:
        """H = I / (2·π·r)  [A/m]"""
        if r < 1e-12:
            raise ValueError("La distancia r no puede ser cero.")
        return I / (2 * math.pi * r)

    @staticmethod
    def _components(H: float, theta_deg: float):
        """Descompone H en (Hx, Hy) dado θ en grados."""
        rad = math.radians(theta_deg)
        return H * math.cos(rad), H * math.sin(rad)

    @classmethod
    def _resultant(cls, *components):
        """Suma vectorial → (Hpx, Hpy, |Hp|, θ_p)."""
        Hpx = sum(c[0] for c in components)
        Hpy = sum(c[1] for c in components)
        Hp  = math.sqrt(Hpx**2 + Hpy**2)
        theta_p = math.degrees(math.atan2(Hpy, Hpx))
        return Hpx, Hpy, Hp, theta_p

    @classmethod
    def _angle_from_conductor_to_point(cls, cx, cy, px, py):
        """
        Dirección del campo H en P producido por un conductor en C.
        H es perpendicular a r y sigue la regla de la mano derecha.
        Si la corriente va en +z, H gira en CCW:
          θ_H = θ_r + 90°  donde θ_r = atan2(py-cy, px-cx)
        """
        theta_r = math.degrees(math.atan2(py - cy, px - cx))
        return (theta_r + 90) % 360

    @classmethod
    def calculate(cls, a_mm: float, point: str) -> dict:
        """
        Calcula el campo H resultante en el punto indicado.

        Args:
            a_mm: Lado del cuadrado en milímetros.
            point: "P1", "P2" o "P3".

        Returns:
            Diccionario estructurado con todos los valores intermedios.
        """
        if a_mm <= 0:
            raise ValueError("El valor de 'a' debe ser positivo.")
        if point not in cls.POINT_COORDS:
            raise ValueError(f"Punto '{point}' no válido. Use P1, P2 o P3.")

        a = a_mm / 1000  # mm → m

        # Coordenadas reales
        conductors = [(x * a, y * a) for x, y in cls.CONDUCTOR_COORDS]
        px, py = (cls.POINT_COORDS[point][0] * a,
                  cls.POINT_COORDS[point][1] * a)

        currents = [cls.I1, cls.I2, cls.I3]

        vectors = []
        for i, ((cx, cy), Ii) in enumerate(zip(conductors, currents)):
            r = math.sqrt((px - cx)**2 + (py - cy)**2)
            H = cls._H_magnitude(Ii, r)
            theta = cls._angle_from_conductor_to_point(cx, cy, px, py)
            Hx, Hy = cls._components(H, theta)
            vectors.append({
                "label":    f"H{i+1}",
                "conductor": (cx, cy),
                "current":  Ii,
                "r":        r,
                "H":        H,
                "theta_deg":theta,
                "Hx":       Hx,
                "Hy":       Hy,
            })

        Hpx, Hpy, Hp, theta_p = cls._resultant(*[(v["Hx"], v["Hy"]) for v in vectors])

        return {
            "a_m":    a,
            "point":  point,
            "point_coords": (px, py),
            "vectors": vectors,
            "resultant": {
                "Hpx":    Hpx,
                "Hpy":    Hpy,
                "Hp":     Hp,
                "theta_p":theta_p,
            },
        }


# ─────────────────────────────────────────────────────────────────────────────
# HELPERS DE UI
# ─────────────────────────────────────────────────────────────────────────────

def _themed_frame(parent, **kw) -> tk.Frame:
    kw.setdefault("bg", COLORS["bg_panel"])
    return tk.Frame(parent, **kw)

def _label(parent, text="", font=FONT_BODY, color=None, **kw) -> tk.Label:
    color = color or COLORS["text_primary"]
    kw.setdefault("bg", parent.cget("bg"))

    return tk.Label(
        parent,
        text=text,
        font=font,
        fg=color,
        **kw
    )

def _separator(parent, orient="horizontal") -> ttk.Separator:
    sep = ttk.Separator(parent, orient=orient)
    return sep

def apply_matplotlib_theme(fig: Figure):
    """Aplica el tema oscuro a una figura de matplotlib."""
    fig.patch.set_facecolor(COLORS["bg_card"])
    for ax in fig.axes:
        ax.set_facecolor(COLORS["bg_panel"])
        ax.tick_params(colors=COLORS["text_secondary"], labelsize=8)
        ax.xaxis.label.set_color(COLORS["text_secondary"])
        ax.yaxis.label.set_color(COLORS["text_secondary"])
        ax.title.set_color(COLORS["text_primary"])
        for spine in ax.spines.values():
            spine.set_edgecolor(COLORS["border"])
        ax.grid(color=COLORS["border"], linestyle="--", alpha=0.5)


# ─────────────────────────────────────────────────────────────────────────────
# WIDGETS PERSONALIZADOS
# ─────────────────────────────────────────────────────────────────────────────

class StyledEntry(tk.Entry):
    def __init__(self, parent, placeholder="", **kw):
        kw.update({
            "bg":               COLORS["bg_entry"],
            "fg":               COLORS["text_primary"],
            "insertbackground": COLORS["accent"],
            "relief":           "flat",
            "font":             FONT_BODY,
            "bd":               0,
        })
        super().__init__(parent, **kw)
        self._placeholder = placeholder
        self._has_placeholder = False
        if placeholder:
            self._show_placeholder()
        self.bind("<FocusIn>",  self._on_focus_in)
        self.bind("<FocusOut>", self._on_focus_out)

    def _show_placeholder(self):
        if not self.get():
            self.insert(0, self._placeholder)
            self.config(fg=COLORS["text_muted"])
            self._has_placeholder = True

    def _on_focus_in(self, _=None):
        if self._has_placeholder:
            self.delete(0, tk.END)
            self.config(fg=COLORS["text_primary"])
            self._has_placeholder = False

    def _on_focus_out(self, _=None):
        if not self.get():
            self._show_placeholder()

    def get_value(self) -> str:
        """Devuelve el valor real (sin placeholder)."""
        if self._has_placeholder:
            return ""
        return self.get()


class StyledButton(tk.Button):
    def __init__(self, parent, text, command=None, style="primary", **kw):
        colors = {
            "primary":  (COLORS["accent"],      COLORS["text_primary"], COLORS["accent_light"]),
            "secondary":(COLORS["bg_card"],      COLORS["text_primary"], COLORS["bg_entry"]),
            "ghost":    (COLORS["bg_panel"],     COLORS["accent"],       COLORS["bg_card"]),
        }
        bg, fg, hover = colors.get(style, colors["primary"])
        kw.update({
            "bg": bg, "fg": fg,
            "activebackground": hover,
            "activeforeground": COLORS["text_primary"],
            "relief": "flat",
            "font": FONT_HEADER,
            "cursor": "hand2",
            "bd": 0,
            "padx": 20, "pady": 8,
        })
        super().__init__(parent, text=text, command=command, **kw)


class ResultCard(tk.Frame):
    """Tarjeta de resultado con etiqueta + valor formateado."""
    def __init__(self, parent, label, value="—", unit="", accent=False, **kw):
        kw.update({"bg": COLORS["bg_card"], "relief": "flat", "bd": 0})
        super().__init__(parent, **kw)

        color = COLORS["accent"] if accent else COLORS["teal"]
        tk.Label(self, text=label, font=FONT_SMALL,
                 fg=COLORS["text_muted"], bg=COLORS["bg_card"]).pack(anchor="w", padx=10, pady=(8, 0))
        self._val_label = tk.Label(self, text=value, font=("Courier New", 12, "bold"),
                                   fg=color, bg=COLORS["bg_card"])
        self._val_label.pack(anchor="w", padx=10)
        if unit:
            tk.Label(self, text=unit, font=FONT_SMALL,
                     fg=COLORS["text_muted"], bg=COLORS["bg_card"]).pack(anchor="w", padx=10, pady=(0, 8))

    def set_value(self, value: str):
        self._val_label.config(text=value)


# ─────────────────────────────────────────────────────────────────────────────
# TAB 1 – CALCULADORA DE CAMPO MAGNÉTICO (3 conductores, 3 puntos)
# ─────────────────────────────────────────────────────────────────────────────

class Tab1(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg=COLORS["bg_dark"])
        self._build()

    # ── construcción de la UI ────────────────────────────────────────────────
    def _build(self):
        # ── Encabezado ──────────────────────────────────────────────────────
        header = _themed_frame(self, bg=COLORS["bg_dark"])
        header.pack(fill="x", padx=24, pady=(20, 0))

        _label(header, "Intensidad de Campo Magnético H",
               font=FONT_TITLE, color=COLORS["text_primary"],
               bg=COLORS["bg_dark"]).pack(anchor="w")
        _label(header, "Tres conductores paralelos con corrientes I₁=1 A  I₂=2 A  I₃=3 A "
               "en vértices de un cuadrado de lado a",
               font=FONT_SMALL, color=COLORS["text_secondary"],
               bg=COLORS["bg_dark"]).pack(anchor="w", pady=(2, 0))

        # línea separadora bajo el header
        sep_frame = tk.Frame(self, bg=COLORS["accent"], height=2)
        sep_frame.pack(fill="x", padx=24, pady=(12, 0))

        # ── Cuerpo principal (izquierda: controles | derecha: gráfica) ──────
        body = _themed_frame(self, bg=COLORS["bg_dark"])
        body.pack(fill="both", expand=True, padx=24, pady=12)

        left  = _themed_frame(body, bg=COLORS["bg_dark"])
        right = _themed_frame(body, bg=COLORS["bg_dark"])
        left.pack(side="left", fill="both", expand=False, padx=(0, 12))
        right.pack(side="left", fill="both", expand=True)

        self._build_controls(left)
        self._build_results(left)
        self._build_plot(right)

    def _build_controls(self, parent):
        card = tk.Frame(parent, bg=COLORS["bg_panel"], relief="flat", bd=0)
        card.pack(fill="x", pady=(0, 10))

        inner = tk.Frame(card, bg=COLORS["bg_panel"])
        inner.pack(padx=16, pady=14)

        _label(inner, "PARÁMETROS DE ENTRADA", font=("Segoe UI", 9, "bold"),
               color=COLORS["accent"], bg=COLORS["bg_panel"]).grid(
               row=0, column=0, columnspan=2, sticky="w", pady=(0, 10))

        # Campo 'a'
        _label(inner, "Lado a (mm):", bg=COLORS["bg_panel"],
               color=COLORS["text_secondary"]).grid(row=1, column=0, sticky="w", pady=4)
        self._entry_a = StyledEntry(inner, placeholder="ej. 100", width=14)
        self._entry_a.grid(row=1, column=1, padx=(8, 0), pady=4, ipady=5)

        # Selector de punto
        _label(inner, "Punto de evaluación:", bg=COLORS["bg_panel"],
               color=COLORS["text_secondary"]).grid(row=2, column=0, sticky="w", pady=4)

        self._punto_var = tk.StringVar(value="P1")
        combo_frame = tk.Frame(inner, bg=COLORS["bg_panel"])
        combo_frame.grid(row=2, column=1, padx=(8, 0), sticky="w")

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Dark.TCombobox",
                        fieldbackground=COLORS["bg_entry"],
                        background=COLORS["bg_entry"],
                        foreground=COLORS["text_primary"],
                        selectbackground=COLORS["accent"],
                        selectforeground=COLORS["text_primary"],
                        bordercolor=COLORS["border"],
                        arrowcolor=COLORS["accent"],
                        relief="flat")

        self._combo = ttk.Combobox(combo_frame, values=["P1", "P2", "P3"],
                                   textvariable=self._punto_var,
                                   state="readonly", width=12,
                                   style="Dark.TCombobox")
        self._combo.pack()

        # Descripción del punto
        self._desc_var = tk.StringVar(value="P1 → Centro del cuadrado")
        _label(inner, textvariable=self._desc_var, font=FONT_SMALL,
               color=COLORS["text_muted"], bg=COLORS["bg_panel"]).grid(
               row=3, column=0, columnspan=2, sticky="w", pady=(0, 8))

        self._combo.bind("<<ComboboxSelected>>", self._update_desc)

        # Botón calcular
        btn = StyledButton(inner, "⟳  Calcular Campo H", command=self._calcular)
        btn.grid(row=4, column=0, columnspan=2, pady=(6, 0), sticky="ew")

        # Mapa de geometría (leyenda visual)
        self._build_geometry_hint(parent)

    def _build_geometry_hint(self, parent):
        """Mini-leyenda ASCII de la geometría."""
        card = tk.Frame(parent, bg=COLORS["bg_panel"], relief="flat")
        card.pack(fill="x", pady=(0, 10))

        _label(card, "GEOMETRÍA", font=("Segoe UI", 9, "bold"),
               color=COLORS["accent"], bg=COLORS["bg_panel"]).pack(anchor="w", padx=16, pady=(12, 4))

        geo_text = (
            "  C2(-a/2, a/2) ──── C1(a/2, a/2)\n"
            "        │                    │\n"
            "    P2(0,-a/2)  P1(0,0)      │\n"
            "        │                    │\n"
            "  C3(-a/2,-a/2) ── P3(a/2,-a/2)\n"
        )
        tk.Label(card, text=geo_text, font=("Courier New", 9),
                 fg=COLORS["text_secondary"], bg=COLORS["bg_panel"],
                 justify="left").pack(padx=16, pady=(0, 8), anchor="w")

        legend_frame = tk.Frame(card, bg=COLORS["bg_panel"])
        legend_frame.pack(padx=16, pady=(0, 10), anchor="w")
        for text, color in [("● Conductor (Cx)", COLORS["conductor"]),
                             ("◆ Punto eval. (Px)", COLORS["point"])]:
            tk.Label(legend_frame, text=text, font=FONT_SMALL,
                     fg=color, bg=COLORS["bg_panel"]).pack(anchor="w")

    def _build_results(self, parent):
        card = tk.Frame(parent, bg=COLORS["bg_panel"], relief="flat")
        card.pack(fill="both", expand=True, pady=(0, 0))

        _label(card, "RESULTADOS", font=("Segoe UI", 9, "bold"),
               color=COLORS["accent"], bg=COLORS["bg_panel"]).pack(anchor="w", padx=16, pady=(12, 6))

        results_scroll = tk.Frame(card, bg=COLORS["bg_panel"])
        results_scroll.pack(fill="both", expand=True, padx=12, pady=(0, 12))

        # Tarjetas de resultado principales
        cards_frame = tk.Frame(results_scroll, bg=COLORS["bg_panel"])
        cards_frame.pack(fill="x", pady=(0, 8))

        self._card_Hp   = ResultCard(cards_frame, "Campo resultante |Hp|", accent=True)
        self._card_Hp.pack(fill="x", pady=3)
        self._card_theta = ResultCard(cards_frame, "Ángulo resultante θp")
        self._card_theta.pack(fill="x", pady=3)
        self._card_Hx   = ResultCard(cards_frame, "Componente Hpx")
        self._card_Hx.pack(fill="x", pady=3)
        self._card_Hy   = ResultCard(cards_frame, "Componente Hpy")
        self._card_Hy.pack(fill="x", pady=3)

        # Tabla de detalle
        _label(card, "DETALLE POR CONDUCTOR", font=("Segoe UI", 9, "bold"),
               color=COLORS["text_muted"], bg=COLORS["bg_panel"]).pack(anchor="w", padx=16, pady=(4, 4))

        self._text_detail = tk.Text(card, height=10, font=FONT_CODE, wrap="none",
                                    bg=COLORS["bg_entry"], fg=COLORS["text_secondary"],
                                    insertbackground=COLORS["accent"], relief="flat",
                                    bd=0, padx=8, pady=6)
        self._text_detail.pack(fill="both", expand=True, padx=12, pady=(0, 12))
        self._text_detail.config(state="disabled")

    def _build_plot(self, parent):
        plot_card = tk.Frame(parent, bg=COLORS["bg_panel"], relief="flat")
        plot_card.pack(fill="both", expand=True)

        header = tk.Frame(plot_card, bg=COLORS["bg_panel"])
        header.pack(fill="x", padx=16, pady=(12, 0))
        _label(header, "VISUALIZACIÓN VECTORIAL", font=("Segoe UI", 9, "bold"),
               color=COLORS["accent"], bg=COLORS["bg_panel"]).pack(side="left")
        _label(header, " — haga clic en los puntos para seleccionarlos",
               font=FONT_SMALL, color=COLORS["text_muted"], bg=COLORS["bg_panel"]).pack(side="left")

        self._fig1 = Figure(figsize=(5, 5), facecolor=COLORS["bg_card"])
        self._ax1  = self._fig1.add_subplot(111)
        self._ax1.set_facecolor(COLORS["bg_panel"])

        self._canvas1 = FigureCanvasTkAgg(self._fig1, master=plot_card)
        self._canvas1.get_tk_widget().pack(fill="both", expand=True, padx=12, pady=12)

        # Barra de herramientas de matplotlib (zoom, pan, guardar)
        toolbar_frame = tk.Frame(plot_card, bg=COLORS["bg_panel"])
        toolbar_frame.pack(fill="x", padx=12)
        toolbar = NavigationToolbar2Tk(self._canvas1, toolbar_frame)
        toolbar.config(background=COLORS["bg_panel"])
        toolbar.update()

        self._draw_initial_geometry()

    def _draw_initial_geometry(self):
        """Dibuja la geometría sin resultados (al arrancar)."""
        ax = self._ax1
        ax.clear()
        ax.set_facecolor(COLORS["bg_panel"])
        apply_matplotlib_theme(self._fig1)

        a = 0.1  # valor por defecto 100 mm (lado del cuadrado)
        h = a / 2  # los conductores/puntos están a ±a/2 del centro
        conductors = [(h, h), (-h, h), (-h, -h)]
        points     = {"P1": (0, 0), "P2": (0, -h), "P3": (h, -h)}

        for i, (cx, cy) in enumerate(conductors, 1):
            ax.plot(cx, cy, "o", color=COLORS["conductor"], ms=12, zorder=5)
            ax.annotate(f"C{i}  I{i}={i}A", (cx, cy),
                        textcoords="offset points", xytext=(10, 6),
                        fontsize=8, color=COLORS["conductor"])

        for name, (px, py) in points.items():
            ax.plot(px, py, "D", color=COLORS["point"], ms=8, zorder=5)
            ax.annotate(name, (px, py),
                        textcoords="offset points", xytext=(8, 6),
                        fontsize=9, color=COLORS["point"], fontweight="bold")

        # Cuadrado de conductores
        sq_x = [h, -h, -h, h, h]
        sq_y = [h,  h, -h, -h, h]
        ax.plot(sq_x, sq_y, "--", color=COLORS["border"], lw=0.8, zorder=1)

        ax.set_title("Geometría del sistema\n(calcule para ver los vectores H)",
                     color=COLORS["text_primary"], fontsize=10, pad=10)
        ax.set_xlabel("x (m)", color=COLORS["text_secondary"])
        ax.set_ylabel("y (m)", color=COLORS["text_secondary"])
        ax.axhline(0, color=COLORS["border"], lw=0.6)
        ax.axvline(0, color=COLORS["border"], lw=0.6)
        ax.tick_params(colors=COLORS["text_secondary"])
        for spine in ax.spines.values():
            spine.set_edgecolor(COLORS["border"])
        ax.set_xlim(-1.6 * h, 1.6 * h)
        ax.set_ylim(-1.6 * h, 1.6 * h)
        ax.grid(True, color=COLORS["border"], linestyle="--", alpha=0.4)
        ax.set_aspect("equal")
        self._canvas1.draw()

    # ── lógica de interacción ─────────────────────────────────────────────────
    def _update_desc(self, _=None):
        desc = {
            "P1": "P1 → Centro del cuadrado    (0, 0)",
            "P2": "P2 → Punto medio lado inf.  (0, −a/2)",
            "P3": "P3 → Esquina inferior der.  (a/2, −a/2)",
        }
        self._desc_var.set(desc.get(self._punto_var.get(), ""))

    def _calcular(self):
        raw = self._entry_a.get_value().strip()
        if not raw:
            messagebox.showwarning("Entrada vacía", "Ingrese el valor de 'a' en milímetros.")
            return
        try:
            a_mm  = float(raw)
            punto = self._punto_var.get()
            res   = MagneticFieldCalculator.calculate(a_mm, punto)
        except ValueError as e:
            messagebox.showerror("Error de cálculo", str(e))
            return

        self._update_result_cards(res)
        self._update_detail_text(res)
        self._update_plot(res)

    def _update_result_cards(self, res):
        r = res["resultant"]
        self._card_Hp.set_value(f"{r['Hp']:.6f} A/m")
        self._card_theta.set_value(f"{r['theta_p']:.3f}°")
        self._card_Hx.set_value(f"{r['Hpx']:+.6f} A/m")
        self._card_Hy.set_value(f"{r['Hpy']:+.6f} A/m")

    def _update_detail_text(self, res):
        self._text_detail.config(state="normal")
        self._text_detail.delete("1.0", tk.END)

        header_line = f"{'Conductor':<10} {'I(A)':<6} {'r(m)':<12} {'H(A/m)':<14} {'θ(°)':<10} {'Hx':<14} {'Hy':<14}\n"
        separator   = "─" * 80 + "\n"
        self._text_detail.insert(tk.END, header_line)
        self._text_detail.insert(tk.END, separator)

        for v in res["vectors"]:
            line = (
                f"{v['label']:<10} {v['current']:<6.1f} "
                f"{v['r']:<12.6f} {v['H']:<14.6f} "
                f"{v['theta_deg']:<10.3f} {v['Hx']:+<14.6f} {v['Hy']:+<14.6f}\n"
            )
            self._text_detail.insert(tk.END, line)

        self._text_detail.insert(tk.END, separator)
        r = res["resultant"]
        self._text_detail.insert(tk.END,
            f"{'RESULTANTE':<10} {'—':<6} {'—':<12} {r['Hp']:<14.6f} "
            f"{r['theta_p']:<10.3f} {r['Hpx']:+<14.6f} {r['Hpy']:+<14.6f}\n"
        )
        self._text_detail.config(state="disabled")

    def _update_plot(self, res):
        ax = self._ax1
        ax.clear()
        ax.set_facecolor(COLORS["bg_panel"])

        a  = res["a_m"]
        h  = a / 2  # conductores/vértices del cuadrado a ±a/2 del centro
        px, py = res["point_coords"]

        conductors = [(h, h), (-h, h), (-h, -h)]
        vec_colors = [COLORS["vec_H1"], COLORS["vec_H2"], COLORS["vec_H3"]]

        # ── cuadrado de referencia ───────────────────────────────────────────
        sq_x = [h, -h, -h, h, h]
        sq_y = [h,  h, -h, -h, h]
        ax.plot(sq_x, sq_y, "--", color=COLORS["border"], lw=0.8, zorder=1)

        # ── conductores ──────────────────────────────────────────────────────
        for i, (cx, cy) in enumerate(conductors, 1):
            ax.plot(cx, cy, "o", color=COLORS["conductor"], ms=12, zorder=5)
            ax.annotate(f" C{i} ({i}A)", (cx, cy),
                        textcoords="offset points", xytext=(6, 6),
                        fontsize=8, color=COLORS["conductor"])

        # ── punto evaluado ────────────────────────────────────────────────────
        ax.plot(px, py, "D", color=COLORS["point"], ms=9, zorder=5)
        ax.annotate(f" {res['point']}", (px, py),
                    textcoords="offset points", xytext=(6, 6),
                    fontsize=10, color=COLORS["point"], fontweight="bold")

        # ── escala de vectores ────────────────────────────────────────────────
        Hp_max = max(v["H"] for v in res["vectors"])
        scale  = a / max(Hp_max, 1e-12)   # vectores hasta la longitud 'a'

        # ── vectores individuales Hi ──────────────────────────────────────────
        patches = []
        for v, col in zip(res["vectors"], vec_colors):
            Hx_s = v["Hx"] * scale
            Hy_s = v["Hy"] * scale
            ax.annotate("",
                xy=(px + Hx_s, py + Hy_s),
                xytext=(px, py),
                arrowprops=dict(arrowstyle="-|>", color=col,
                                lw=1.6, mutation_scale=12),
                zorder=6,
            )
            patches.append(mpatches.Patch(color=col, label=f"{v['label']}  (θ={v['theta_deg']:.1f}°)"))

        # ── vector resultante ─────────────────────────────────────────────────
        r   = res["resultant"]
        Hpx_s = r["Hpx"] * scale
        Hpy_s = r["Hpy"] * scale
        ax.annotate("",
            xy=(px + Hpx_s, py + Hpy_s),
            xytext=(px, py),
            arrowprops=dict(arrowstyle="-|>", color=COLORS["vec_Hp"],
                            lw=2.4, mutation_scale=15),
            zorder=7,
        )
        patches.append(mpatches.Patch(color=COLORS["vec_Hp"],
                                      label=f"Hp = {r['Hp']:.4f} A/m  (θ={r['theta_p']:.1f}°)"))

        ax.legend(handles=patches, fontsize=8, loc="upper right",
                  facecolor=COLORS["bg_card"], edgecolor=COLORS["border"],
                  labelcolor=COLORS["text_primary"])

        ax.set_title(f"Campo H en {res['point']}  (a = {a*1000:.1f} mm)",
                     color=COLORS["text_primary"], fontsize=10, pad=10)
        ax.set_xlabel("x (m)", color=COLORS["text_secondary"])
        ax.set_ylabel("y (m)", color=COLORS["text_secondary"])
        ax.axhline(0, color=COLORS["border"], lw=0.6)
        ax.axvline(0, color=COLORS["border"], lw=0.6)
        ax.tick_params(colors=COLORS["text_secondary"])
        for spine in ax.spines.values():
            spine.set_edgecolor(COLORS["border"])
        margin = 1.8 * a
        ax.set_xlim(-margin, margin)
        ax.set_ylim(-margin, margin)
        ax.grid(True, color=COLORS["border"], linestyle="--", alpha=0.4)
        ax.set_aspect("equal")
        apply_matplotlib_theme(self._fig1)
        self._canvas1.draw()


# ─────────────────────────────────────────────────────────────────────────────
# TAB 2 – H vs. DISTANCIA RADIAL  (conductor infinito)
# ─────────────────────────────────────────────────────────────────────────────

class Tab2(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg=COLORS["bg_dark"])
        self._build()

    def _build(self):
        header = _themed_frame(self, bg=COLORS["bg_dark"])
        header.pack(fill="x", padx=24, pady=(20, 0))
        _label(header, "H vs. Distancia Radial", font=FONT_TITLE,
               color=COLORS["text_primary"], bg=COLORS["bg_dark"]).pack(anchor="w")
        _label(header, "Conductor recto infinito  •  H(r) = I / (2πr)",
               font=FONT_SMALL, color=COLORS["text_secondary"], bg=COLORS["bg_dark"]).pack(anchor="w", pady=(2, 0))
        tk.Frame(self, bg=COLORS["accent"], height=2).pack(fill="x", padx=24, pady=(12, 0))

        body = _themed_frame(self, bg=COLORS["bg_dark"])
        body.pack(fill="both", expand=True, padx=24, pady=12)

        left  = tk.Frame(body, bg=COLORS["bg_panel"], relief="flat")
        right = tk.Frame(body, bg=COLORS["bg_panel"], relief="flat")
        left.pack(side="left", fill="y", padx=(0, 12), pady=0)
        right.pack(side="left", fill="both", expand=True)

        self._build_inputs(left)
        self._build_plot(right)

    def _build_inputs(self, parent):
        inner = tk.Frame(parent, bg=COLORS["bg_panel"])
        inner.pack(padx=16, pady=16, fill="x")

        _label(inner, "PARÁMETROS", font=("Segoe UI", 9, "bold"),
               color=COLORS["accent"], bg=COLORS["bg_panel"]).grid(
               row=0, column=0, columnspan=2, sticky="w", pady=(0, 10))

        fields = [
            ("Corriente I (A):",       "3",   "_e_I"),
            ("Radio mínimo r_min (m):", "0.1", "_e_rmin"),
            ("Radio máximo r_max (m):", "5",   "_e_rmax"),
        ]
        for i, (label, default, attr) in enumerate(fields, 1):
            _label(inner, label, bg=COLORS["bg_panel"],
                   color=COLORS["text_secondary"]).grid(row=i, column=0, sticky="w", pady=4)
            entry = StyledEntry(inner, placeholder=default, width=12)
            entry.grid(row=i, column=1, padx=(8, 0), pady=4, ipady=5)
            entry.insert(0, default)
            entry._has_placeholder = False
            setattr(self, attr, entry)

        StyledButton(inner, "⟳  Calcular y Graficar", command=self._calcular).grid(
            row=4, column=0, columnspan=2, pady=(14, 0), sticky="ew")

        # Resultados
        _label(inner, "RESULTADOS", font=("Segoe UI", 9, "bold"),
               color=COLORS["accent"], bg=COLORS["bg_panel"]).grid(
               row=5, column=0, columnspan=2, sticky="w", pady=(16, 6))

        self._cards = {}
        for i, (key, lbl) in enumerate([
            ("k",     "Constante k  (A·m)"),
            ("H_max", "H máx. en r_min"),
            ("H_min", "H mín. en r_max"),
        ]):
            c = ResultCard(inner, lbl, accent=(key == "H_max"))
            c.grid(row=6 + i, column=0, columnspan=2, sticky="ew", pady=2)
            self._cards[key] = c

        # Evaluar en punto específico
        _label(inner, "EVALUAR EN r ESPECÍFICO", font=("Segoe UI", 9, "bold"),
               color=COLORS["accent"], bg=COLORS["bg_panel"]).grid(
               row=9, column=0, columnspan=2, sticky="w", pady=(16, 6))
        _label(inner, "r (m):", bg=COLORS["bg_panel"],
               color=COLORS["text_secondary"]).grid(row=10, column=0, sticky="w", pady=4)
        self._e_rspec = StyledEntry(inner, placeholder="ej. 2.5", width=12)
        self._e_rspec.grid(row=10, column=1, padx=(8, 0), pady=4, ipady=5)
        StyledButton(inner, "Evaluar punto", command=self._eval_point,
                     style="ghost").grid(row=11, column=0, columnspan=2, sticky="ew", pady=4)
        self._lbl_rspec = _label(inner, "—", font=FONT_MONO,
                                  color=COLORS["teal"], bg=COLORS["bg_panel"])
        self._lbl_rspec.grid(row=12, column=0, columnspan=2, sticky="w", pady=(2, 0))

    def _build_plot(self, parent):
        _label(parent, "GRÁFICA H(r)", font=("Segoe UI", 9, "bold"),
               color=COLORS["accent"], bg=COLORS["bg_panel"]).pack(anchor="w", padx=16, pady=(12, 4))

        self._fig2 = Figure(figsize=(6, 4.5), facecolor=COLORS["bg_card"])
        self._ax2  = self._fig2.add_subplot(111)
        self._canvas2 = FigureCanvasTkAgg(self._fig2, master=parent)
        self._canvas2.get_tk_widget().pack(fill="both", expand=True, padx=12, pady=(0, 8))
        toolbar = NavigationToolbar2Tk(self._canvas2, parent)
        toolbar.config(background=COLORS["bg_panel"])
        toolbar.update()

        _label(parent, "REPRESENTACIÓN LÍNEAS DE CAMPO", font=("Segoe UI", 9, "bold"),
               color=COLORS["accent"], bg=COLORS["bg_panel"]).pack(anchor="w", padx=16, pady=(8, 4))

        self._fig2b = Figure(figsize=(6, 3), facecolor=COLORS["bg_card"])
        self._ax2b  = self._fig2b.add_subplot(111, aspect="equal")
        self._canvas2b = FigureCanvasTkAgg(self._fig2b, master=parent)
        self._canvas2b.get_tk_widget().pack(fill="both", expand=True, padx=12, pady=(0, 12))

        self._draw_field_lines(I=3.0, r_max=5.0)

    def _calcular(self):
        try:
            I     = float(self._e_I.get_value()    or self._e_I.get())
            r_min = float(self._e_rmin.get_value() or self._e_rmin.get())
            r_max = float(self._e_rmax.get_value() or self._e_rmax.get())
            if r_min <= 0 or r_max <= 0:
                raise ValueError("Los radios deben ser positivos.")
            if r_max <= r_min:
                raise ValueError("r_max debe ser mayor que r_min.")

            k = I / (2 * np.pi)
            r = np.linspace(r_min, r_max, 400)
            H = k / r

            self._cards["k"].set_value(f"{k:.5f} A·m")
            self._cards["H_max"].set_value(f"{H[0]:.5f} A/m")
            self._cards["H_min"].set_value(f"{H[-1]:.5f} A/m")

            ax = self._ax2
            ax.clear()
            ax.set_facecolor(COLORS["bg_panel"])

            ax.plot(r, H, color=COLORS["accent"], lw=2, label=f"H(r) = {k:.3f} / r")
            ax.fill_between(r, H, alpha=0.08, color=COLORS["accent"])
            ax.set_title("Campo magnético H en función de la distancia radial",
                         color=COLORS["text_primary"], fontsize=10)
            ax.set_xlabel("Distancia r (m)", color=COLORS["text_secondary"])
            ax.set_ylabel("Campo H (A/m)", color=COLORS["text_secondary"])
            ax.legend(fontsize=9, facecolor=COLORS["bg_card"],
                      edgecolor=COLORS["border"], labelcolor=COLORS["text_primary"])

            apply_matplotlib_theme(self._fig2)
            self._canvas2.draw()
            self._draw_field_lines(I, r_max)

        except ValueError as e:
            messagebox.showerror("Error", str(e))

    def _eval_point(self):
        try:
            r_val = float(self._e_rspec.get_value() or self._e_rspec.get())
            I     = float(self._e_I.get_value()     or self._e_I.get())
            k = I / (2 * np.pi)
            H = k / r_val
            self._lbl_rspec.config(text=f"H(r={r_val} m) = {H:.6f} A/m")
        except (ValueError, ZeroDivisionError):
            self._lbl_rspec.config(text="Ingrese valores válidos primero.")

    def _draw_field_lines(self, I: float, r_max: float):
        ax = self._ax2b
        ax.clear()
        ax.set_facecolor(COLORS["bg_panel"])

        n_rings = 7
        k = I / (2 * np.pi)
        for i in range(1, n_rings + 1):
            r = r_max * i / n_rings
            H = k / r
            alpha = max(0.15, 1.0 - 0.12 * i)
            circle = plt.Circle((0, 0), r, fill=False,
                                 color=COLORS["blue"], lw=1.2, alpha=alpha)
            ax.add_patch(circle)
            ax.annotate(f"{H:.3f}", (0, r),
                        textcoords="offset points", xytext=(4, 2),
                        fontsize=6.5, color=COLORS["text_muted"])

        ax.plot(0, 0, "o", color=COLORS["conductor"], ms=10, zorder=5,
                label="Conductor (I saliente)")
        ax.set_xlim(-r_max * 1.1, r_max * 1.1)
        ax.set_ylim(-r_max * 1.1, r_max * 1.1)
        ax.set_title("Líneas de campo concéntricas  (valores en A/m)",
                     color=COLORS["text_primary"], fontsize=9)
        ax.set_aspect("equal")
        ax.legend(fontsize=8, facecolor=COLORS["bg_card"],
                  edgecolor=COLORS["border"], labelcolor=COLORS["text_primary"])
        apply_matplotlib_theme(self._fig2b)
        self._canvas2b.draw()


# ─────────────────────────────────────────────────────────────────────────────
# TAB 3 – H vs. ÁNGULO  (arco circular de corriente)
# ─────────────────────────────────────────────────────────────────────────────

class Tab3(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg=COLORS["bg_dark"])
        self._build()

    def _build(self):
        header = _themed_frame(self, bg=COLORS["bg_dark"])
        header.pack(fill="x", padx=24, pady=(20, 0))
        _label(header, "H vs. Ángulo (arco circular)", font=FONT_TITLE,
               color=COLORS["text_primary"], bg=COLORS["bg_dark"]).pack(anchor="w")
        _label(header, "Arco de corriente  •  H(θ) = I·θ / (4π·R)   (campo en el centro de un arco circular)",
               font=FONT_SMALL, color=COLORS["text_secondary"], bg=COLORS["bg_dark"]).pack(anchor="w", pady=(2, 0))
        tk.Frame(self, bg=COLORS["accent"], height=2).pack(fill="x", padx=24, pady=(12, 0))

        body = _themed_frame(self, bg=COLORS["bg_dark"])
        body.pack(fill="both", expand=True, padx=24, pady=12)

        left  = tk.Frame(body, bg=COLORS["bg_panel"], relief="flat")
        right = tk.Frame(body, bg=COLORS["bg_panel"], relief="flat")
        left.pack(side="left", fill="y", padx=(0, 12))
        right.pack(side="left", fill="both", expand=True)

        self._build_inputs(left)
        self._build_plot(right)

    def _build_inputs(self, parent):
        inner = tk.Frame(parent, bg=COLORS["bg_panel"])
        inner.pack(padx=16, pady=16, fill="x")

        _label(inner, "PARÁMETROS", font=("Segoe UI", 9, "bold"),
               color=COLORS["accent"], bg=COLORS["bg_panel"]).grid(
               row=0, column=0, columnspan=2, sticky="w", pady=(0, 10))

        fields = [("Corriente I (A):", "5", "_e3_I"),
                  ("Radio R (m):",    "0.2", "_e3_R")]
        for i, (lbl, default, attr) in enumerate(fields, 1):
            _label(inner, lbl, bg=COLORS["bg_panel"],
                   color=COLORS["text_secondary"]).grid(row=i, column=0, sticky="w", pady=4)
            e = StyledEntry(inner, width=12)
            e.grid(row=i, column=1, padx=(8, 0), pady=4, ipady=5)
            e.insert(0, default)
            setattr(self, attr, e)

        StyledButton(inner, "⟳  Calcular y Graficar", command=self._calcular).grid(
            row=3, column=0, columnspan=2, pady=(14, 0), sticky="ew")

        _label(inner, "RESULTADOS", font=("Segoe UI", 9, "bold"),
               color=COLORS["accent"], bg=COLORS["bg_panel"]).grid(
               row=4, column=0, columnspan=2, sticky="w", pady=(16, 6))

        self._c_k    = ResultCard(inner, "Constante k = I/(4πR)")
        self._c_Hmax = ResultCard(inner, "H máx. (θ = 2π)", accent=True)
        self._c_Hmin = ResultCard(inner, "H mín. (θ → 0⁺)")
        for i, c in enumerate([self._c_k, self._c_Hmax, self._c_Hmin], 5):
            c.grid(row=i, column=0, columnspan=2, sticky="ew", pady=2)

    def _build_plot(self, parent):
        _label(parent, "GRÁFICA H(θ)", font=("Segoe UI", 9, "bold"),
               color=COLORS["accent"], bg=COLORS["bg_panel"]).pack(anchor="w", padx=16, pady=(12, 4))

        self._fig3 = Figure(figsize=(6, 5), facecolor=COLORS["bg_card"])
        self._ax3  = self._fig3.add_subplot(111)
        self._canvas3 = FigureCanvasTkAgg(self._fig3, master=parent)
        self._canvas3.get_tk_widget().pack(fill="both", expand=True, padx=12, pady=(0, 8))
        toolbar = NavigationToolbar2Tk(self._canvas3, parent)
        toolbar.config(background=COLORS["bg_panel"])
        toolbar.update()

    def _calcular(self):
        try:
            I = float(self._e3_I.get())
            R = float(self._e3_R.get())
            if R <= 0:
                raise ValueError("R debe ser positivo.")

            k     = I / (4 * np.pi * R)
            theta = np.linspace(0.05, 2 * np.pi, 500)
            H     = k * theta

            self._c_k.set_value(f"{k:.5f}")
            self._c_Hmax.set_value(f"{H[-1]:.5f} A/m")
            self._c_Hmin.set_value(f"{H[0]:.5f} A/m")

            ax = self._ax3
            ax.clear()
            ax.set_facecolor(COLORS["bg_panel"])

            ax.plot(theta, H, color=COLORS["teal"], lw=2,
                    label=f"H(θ) = {k:.3f} · θ")
            ax.fill_between(theta, H, alpha=0.08, color=COLORS["teal"])

            xticks = [0, np.pi/2, np.pi, 3*np.pi/2, 2*np.pi]
            xlabels = ["0", "π/2", "π", "3π/2", "2π"]
            ax.set_xticks(xticks)
            ax.set_xticklabels(xlabels, fontsize=9)
            ax.set_title("Campo H en función del ángulo θ del arco",
                         color=COLORS["text_primary"], fontsize=10)
            ax.set_xlabel("Ángulo θ (rad)", color=COLORS["text_secondary"])
            ax.set_ylabel("Campo H (A/m)", color=COLORS["text_secondary"])
            ax.legend(fontsize=9, facecolor=COLORS["bg_card"],
                      edgecolor=COLORS["border"], labelcolor=COLORS["text_primary"])
            apply_matplotlib_theme(self._fig3)
            self._canvas3.draw()

        except ValueError as e:
            messagebox.showerror("Error", str(e))


# ─────────────────────────────────────────────────────────────────────────────
# TAB 4 – H vs. ÁNGULO CON EVALUACIÓN EN θ ESPECÍFICO
# ─────────────────────────────────────────────────────────────────────────────

class Tab4(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg=COLORS["bg_dark"])
        self._build()
        self._r = None  # último rango r para poder re-evaluar

    def _build(self):
        header = _themed_frame(self, bg=COLORS["bg_dark"])
        header.pack(fill="x", padx=24, pady=(20, 0))
        _label(header, "Evaluación en θ Específico", font=FONT_TITLE,
               color=COLORS["text_primary"], bg=COLORS["bg_dark"]).pack(anchor="w")
        _label(header, "Igual que la pestaña anterior, con la posibilidad de "
               "evaluar H en un ángulo puntual y marcarlo en la gráfica.",
               font=FONT_SMALL, color=COLORS["text_secondary"], bg=COLORS["bg_dark"]).pack(anchor="w", pady=(2, 0))
        tk.Frame(self, bg=COLORS["accent"], height=2).pack(fill="x", padx=24, pady=(12, 0))

        body = _themed_frame(self, bg=COLORS["bg_dark"])
        body.pack(fill="both", expand=True, padx=24, pady=12)

        left  = tk.Frame(body, bg=COLORS["bg_panel"], relief="flat")
        right = tk.Frame(body, bg=COLORS["bg_panel"], relief="flat")
        left.pack(side="left", fill="y", padx=(0, 12))
        right.pack(side="left", fill="both", expand=True)

        self._build_inputs(left)
        self._build_plot(right)

    def _build_inputs(self, parent):
        inner = tk.Frame(parent, bg=COLORS["bg_panel"])
        inner.pack(padx=16, pady=16, fill="x")

        _label(inner, "PARÁMETROS", font=("Segoe UI", 9, "bold"),
               color=COLORS["accent"], bg=COLORS["bg_panel"]).grid(
               row=0, column=0, columnspan=2, sticky="w", pady=(0, 10))

        fields = [("Corriente I (A):", "5",   "_e4_I"),
                  ("Radio R (m):",    "0.2",  "_e4_R"),
                  ("Ángulo θ (rad):", "1.571","_e4_theta")]
        for i, (lbl, default, attr) in enumerate(fields, 1):
            _label(inner, lbl, bg=COLORS["bg_panel"],
                   color=COLORS["text_secondary"]).grid(row=i, column=0, sticky="w", pady=4)
            e = StyledEntry(inner, width=12)
            e.grid(row=i, column=1, padx=(8, 0), pady=4, ipady=5)
            e.insert(0, default)
            setattr(self, attr, e)

        # Sugerencias de ángulo
        _label(inner, "Ángulos comunes:", font=FONT_SMALL,
               color=COLORS["text_muted"], bg=COLORS["bg_panel"]).grid(
               row=4, column=0, columnspan=2, sticky="w", pady=(8, 2))
        sugg_frame = tk.Frame(inner, bg=COLORS["bg_panel"])
        sugg_frame.grid(row=5, column=0, columnspan=2, sticky="w")
        for label, val in [("π/4", np.pi/4), ("π/2", np.pi/2),
                            ("π", np.pi),    ("2π", 2*np.pi)]:
            def make_cmd(v=val):
                return lambda: (self._e4_theta.delete(0, tk.END),
                                self._e4_theta.insert(0, f"{v:.4f}"))
            tk.Button(sugg_frame, text=label, font=FONT_SMALL,
                      bg=COLORS["bg_entry"], fg=COLORS["accent"],
                      activebackground=COLORS["accent_dim"],
                      activeforeground=COLORS["text_primary"],
                      relief="flat", cursor="hand2", bd=0,
                      padx=8, pady=2,
                      command=make_cmd()).pack(side="left", padx=2)

        StyledButton(inner, "⟳  Calcular y Graficar", command=self._calcular).grid(
            row=6, column=0, columnspan=2, pady=(14, 0), sticky="ew")

        _label(inner, "RESULTADOS", font=("Segoe UI", 9, "bold"),
               color=COLORS["accent"], bg=COLORS["bg_panel"]).grid(
               row=7, column=0, columnspan=2, sticky="w", pady=(16, 6))

        self._c_k       = ResultCard(inner, "Constante k = I/R")
        self._c_H_theta = ResultCard(inner, "H en θ especificado", accent=True)
        self._c_Hmax    = ResultCard(inner, "H máx.")
        self._c_Hmin    = ResultCard(inner, "H mín.")
        for i, c in enumerate([self._c_k, self._c_H_theta, self._c_Hmax, self._c_Hmin], 8):
            c.grid(row=i, column=0, columnspan=2, sticky="ew", pady=2)

        # Fórmula simbólica
        _label(inner, "FÓRMULA APLICADA", font=("Segoe UI", 9, "bold"),
               color=COLORS["accent"], bg=COLORS["bg_panel"]).grid(
               row=12, column=0, columnspan=2, sticky="w", pady=(14, 4))
        self._lbl_formula = tk.Label(inner, text="H(θ) = k · θ\nk = I / (4πR)",
                                     font=("Courier New", 10),
                                     fg=COLORS["text_secondary"], bg=COLORS["bg_panel"],
                                     justify="left")
        self._lbl_formula.grid(row=13, column=0, columnspan=2, sticky="w")

    def _build_plot(self, parent):
        _label(parent, "GRÁFICA H(θ)  CON PUNTO EVALUADO", font=("Segoe UI", 9, "bold"),
               color=COLORS["accent"], bg=COLORS["bg_panel"]).pack(anchor="w", padx=16, pady=(12, 4))

        self._fig4 = Figure(figsize=(6, 5), facecolor=COLORS["bg_card"])
        self._ax4  = self._fig4.add_subplot(111)
        self._canvas4 = FigureCanvasTkAgg(self._fig4, master=parent)
        self._canvas4.get_tk_widget().pack(fill="both", expand=True, padx=12, pady=(0, 8))
        toolbar = NavigationToolbar2Tk(self._canvas4, parent)
        toolbar.config(background=COLORS["bg_panel"])
        toolbar.update()

    def _calcular(self):
        try:
            I     = float(self._e4_I.get())
            R     = float(self._e4_R.get())
            theta_val = float(self._e4_theta.get())
            if R <= 0:
                raise ValueError("R debe ser positivo.")
            if theta_val <= 0:
                raise ValueError("θ debe ser positivo.")

            k     = I / (4 * np.pi * R)
            theta = np.linspace(0.05, 2 * np.pi, 500)
            H     = k * theta
            H_at  = k * theta_val

            self._c_k.set_value(f"{k:.5f}")
            self._c_H_theta.set_value(f"{H_at:.6f} A/m")
            self._c_Hmax.set_value(f"{H[-1]:.5f} A/m")
            self._c_Hmin.set_value(f"{H[0]:.5f} A/m")
            self._lbl_formula.config(
                text=f"H(θ) = k · θ\nk = I / (4πR) = {I} / (4π·{R}) = {k:.4f}\n"
                     f"H({theta_val:.3f}) = {k:.4f} · {theta_val:.3f} = {H_at:.4f} A/m"
            )

            ax = self._ax4
            ax.clear()
            ax.set_facecolor(COLORS["bg_panel"])

            ax.plot(theta, H, color=COLORS["purple"], lw=2,
                    label=f"H(θ) = {k:.3f} · θ")
            ax.fill_between(theta, H, alpha=0.07, color=COLORS["purple"])

            # Punto evaluado
            ax.plot(theta_val, H_at, "o", color=COLORS["accent"], ms=10,
                    zorder=6, label=f"θ={theta_val:.3f} rad → H={H_at:.4f} A/m")
            ax.vlines(theta_val, 0, H_at, colors=COLORS["accent"],
                      linestyles="dashed", lw=1)
            ax.hlines(H_at, 0, theta_val, colors=COLORS["accent"],
                      linestyles="dashed", lw=1)
            ax.annotate(f"  H={H_at:.4f}",
                        (theta_val, H_at),
                        textcoords="offset points", xytext=(8, 4),
                        fontsize=8.5, color=COLORS["accent"])

            xticks = [0, np.pi/2, np.pi, 3*np.pi/2, 2*np.pi]
            xlabels = ["0", "π/2", "π", "3π/2", "2π"]
            ax.set_xticks(xticks)
            ax.set_xticklabels(xlabels, fontsize=9)
            ax.set_title("Campo H vs. ángulo θ con evaluación en punto específico",
                         color=COLORS["text_primary"], fontsize=10)
            ax.set_xlabel("Ángulo θ (rad)", color=COLORS["text_secondary"])
            ax.set_ylabel("Campo H (A/m)", color=COLORS["text_secondary"])
            ax.legend(fontsize=8.5, facecolor=COLORS["bg_card"],
                      edgecolor=COLORS["border"], labelcolor=COLORS["text_primary"])
            apply_matplotlib_theme(self._fig4)
            self._canvas4.draw()

        except ValueError as e:
            messagebox.showerror("Error", str(e))


# ─────────────────────────────────────────────────────────────────────────────
# TAB "ACERCA DE" – información del proyecto
# ─────────────────────────────────────────────────────────────────────────────

class TabAbout(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent, bg=COLORS["bg_dark"])
        self._build()

    def _build(self):
        outer = tk.Frame(self, bg=COLORS["bg_dark"])
        outer.pack(expand=True, pady=40, padx=60)

        # Logo / título
        tk.Frame(outer, bg=COLORS["accent"], height=4, width=80).pack(anchor="w", pady=(0, 16))
        _label(outer, "Simulador de Campo Magnético H", font=("Segoe UI", 22, "bold"),
               color=COLORS["text_primary"], bg=COLORS["bg_dark"]).pack(anchor="w")
        _label(outer, "Versión 4.1  •  Proyecto académico de electromagnetismo",
               font=FONT_SMALL, color=COLORS["text_secondary"], bg=COLORS["bg_dark"]).pack(anchor="w", pady=(4, 24))

        # Tarjetas de módulos
        modules = [
            ("① Calculadora vectorial",
             "Determina la intensidad H resultante en tres puntos de evaluación "
             "(P1, P2, P3) para un sistema de tres conductores con corrientes "
             "I₁=1 A, I₂=2 A, I₃=3 A dispuestos en los vértices de un cuadrado "
             "de lado a. Incluye descomposición vectorial y visualización 2D escalada."),
            ("② H vs. Distancia radial",
             "Simula H(r) = I/(2πr) para un conductor recto infinito. Permite "
             "configurar la corriente y el rango radial. Incluye representación "
             "de las líneas de campo concéntricas con indicación de magnitud."),
            ("③ H vs. Ángulo",
             "Calcula H(θ) = I/(R·θ) para una fuente de corriente en arco circular. "
             "Genera la gráfica completa de 0 a 2π con indicación de valores extremos."),
            ("④ Evaluación en θ específico",
             "Extiende la pestaña anterior permitiendo evaluar H en un ángulo "
             "puntual con marcador interactivo en la gráfica y botones de ángulos "
             "comunes (π/4, π/2, π, 2π)."),
        ]

        for title, desc in modules:
            card = tk.Frame(outer, bg=COLORS["bg_panel"], relief="flat")
            card.pack(fill="x", pady=4)
            inner = tk.Frame(card, bg=COLORS["bg_panel"])
            inner.pack(padx=16, pady=12, fill="x")
            _label(inner, title, font=("Segoe UI", 11, "bold"),
                   color=COLORS["accent"], bg=COLORS["bg_panel"]).pack(anchor="w")
            _label(inner, desc, font=FONT_SMALL, color=COLORS["text_secondary"],
                   bg=COLORS["bg_panel"], wraplength=620, justify="left").pack(anchor="w", pady=(4, 0))

        # Créditos
        tk.Frame(outer, bg=COLORS["border"], height=1).pack(fill="x", pady=20)
        credits = (
            "Herramientas: Python 3 · tkinter · matplotlib · numpy\n"
            "Tema visual: oscuro profesional con acento #c8512a\n"
            "Estructura: MVC desacoplado  (cálculo ↔ UI independientes)"
        )
        _label(outer, credits, font=FONT_SMALL, color=COLORS["text_muted"],
               bg=COLORS["bg_dark"], justify="left").pack(anchor="w")


# ─────────────────────────────────────────────────────────────────────────────
# VENTANA PRINCIPAL
# ─────────────────────────────────────────────────────────────────────────────

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Simulador de Campo Magnético H")
        self.geometry("1200x780")
        self.minsize(900, 620)
        self.configure(bg=COLORS["bg_dark"])

        self._configure_styles()
        self._build_titlebar()
        self._build_notebook()

    def _configure_styles(self):
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("Custom.TNotebook",
                        background=COLORS["bg_dark"],
                        borderwidth=0)
        style.configure("Custom.TNotebook.Tab",
                        background=COLORS["bg_panel"],
                        foreground=COLORS["text_secondary"],
                        padding=(16, 8),
                        font=("Segoe UI", 9),
                        borderwidth=0)
        style.map("Custom.TNotebook.Tab",
                  background=[("selected", COLORS["bg_card"])],
                  foreground=[("selected", COLORS["accent"])],
                  relief=[("selected", "flat")])
        style.configure("Custom.TNotebook.Tab",
                        relief="flat", borderwidth=0)

    def _build_titlebar(self):
        bar = tk.Frame(self, bg=COLORS["bg_panel"], height=40)
        bar.pack(fill="x", side="top")

        tk.Frame(bar, bg=COLORS["accent"], width=4).pack(side="left", fill="y")
        _label(bar, "  ∇ Simulador de Campo Magnético H",
               font=("Segoe UI", 11, "bold"),
               color=COLORS["text_primary"], bg=COLORS["bg_panel"]).pack(side="left", pady=8)
        _label(bar, "Electromagnetismo · Python 3",
               font=FONT_SMALL, color=COLORS["text_muted"],
               bg=COLORS["bg_panel"]).pack(side="right", padx=16, pady=8)

    def _build_notebook(self):
        nb = ttk.Notebook(self, style="Custom.TNotebook")
        nb.pack(fill="both", expand=True, padx=0, pady=0)

        tabs = [
            (Tab1,     "① Calc. vectorial"),
            (Tab2,     "② H vs. r"),
            (Tab3,     "③ H vs. θ"),
            (Tab4,     "④ θ específico"),
            (TabAbout, "ℹ  Acerca de"),
        ]
        for TabClass, label in tabs:
            frame = TabClass(nb)
            nb.add(frame, text=f"  {label}  ")


# ─────────────────────────────────────────────────────────────────────────────
# PUNTO DE ENTRADA
# ─────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    app = App()
    app.mainloop()