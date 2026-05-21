# ============================================================
#  MÓDULO: vista_info.py
#  Ventanas informativas: rangos de clasificación e instrucciones
# ============================================================

import tkinter as tk
from tkinter import ttk

import funciones
from estilos import BG_VENTANA, BG_CARD, FG_TITULO, FG_TEXTO


class VentanaRangos(tk.Toplevel):
    """Muestra la tabla de rangos de clasificación semanal."""

    def __init__(self, padre):
        super().__init__(padre)
        self.title("Rangos de clasificación")
        self.geometry("580x400")
        self.resizable(False, False)
        self.configure(bg=BG_VENTANA)
        self._construir_ui()

    def _construir_ui(self):
        marco = ttk.Frame(self, style="Card.TFrame", padding=20)
        marco.place(relx=0.5, rely=0.03, anchor="n", relwidth=0.94, relheight=0.94)

        ttk.Label(marco,
                  text="📊  Rangos de clasificación semanal",
                  style="Header.TLabel").pack(pady=(0, 14))

        columnas = ("rango", "clasificacion")
        tabla = ttk.Treeview(marco, columns=columnas, show="headings", height=6)

        tabla.heading("rango",         text="Rango (mm)")
        tabla.heading("clasificacion", text="Clasificación")
        tabla.column("rango",          width=160, anchor="center")
        tabla.column("clasificacion",  width=360, anchor="w")

        for rango, clasif in funciones.obtener_rangos():
            tabla.insert("", "end", values=(rango, clasif))

        tabla.pack(fill="both", expand=True, padx=4, pady=(0, 12))

        ttk.Separator(marco, orient="horizontal").pack(fill="x", pady=(0, 8))

        ttk.Button(marco,
                   text="Cerrar",
                   command=self.destroy,
                   style="Danger.TButton").pack(fill="x")


# ============================================================

class VentanaInstrucciones(tk.Toplevel):
    """Muestra la guía rápida de uso del programa."""

    def __init__(self, padre):
        super().__init__(padre)
        self.title("Instrucciones de uso")
        self.geometry("540x400")
        self.resizable(False, False)
        self.configure(bg=BG_VENTANA)
        self._construir_ui()

    def _construir_ui(self):
        marco = ttk.Frame(self, style="Card.TFrame", padding=24)
        marco.place(relx=0.5, rely=0.03, anchor="n", relwidth=0.94, relheight=0.94)

        ttk.Label(marco,
                  text="ℹ️  Instrucciones de uso",
                  style="Header.TLabel").pack(pady=(0, 14))

        ttk.Separator(marco, orient="horizontal").pack(fill="x", pady=(0, 12))

        # Caja de texto con fondo coherente con BG_CARD
        caja = tk.Frame(marco, bg="#e8f5e9", bd=1, relief="solid")
        caja.pack(fill="both", expand=True)

        texto = "\n".join(funciones.obtener_instrucciones())

        tk.Label(caja,
                 text=texto,
                 justify="left",
                 bg="#e8f5e9",
                 fg=FG_TEXTO,
                 anchor="nw",
                 font=("Segoe UI", 11),
                 padx=14,
                 pady=14,
                 wraplength=460).pack(fill="both", expand=True)

        ttk.Separator(marco, orient="horizontal").pack(fill="x", pady=(12, 8))

        ttk.Button(marco,
                   text="Cerrar",
                   command=self.destroy,
                   style="Danger.TButton").pack(fill="x")
