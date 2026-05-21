# ============================================================
#  MÓDULO: vista_resultados.py
#  Ventana que muestra el reporte semanal de precipitación
# ============================================================

import tkinter as tk
from tkinter import ttk

import funciones
from estilos import BG_VENTANA, BG_CARD, FG_TITULO, FG_ACENTO

DIAS_SEMANA = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]


class VentanaResultados(tk.Toplevel):
    """Reporte completo: tabla diaria, total, promedio y clasificación."""

    def __init__(self, padre, precipitaciones: list[float]):
        super().__init__(padre)
        self.title("Reporte semanal")
        self.geometry("720x530")
        self.resizable(False, False)
        self.configure(bg=BG_VENTANA)

        self._datos = precipitaciones
        self._construir_ui()

    # ----------------------------------------------------------
    def _construir_ui(self):
        total         = funciones.calcular_total(self._datos)
        promedio      = funciones.calcular_promedio(total)
        clasificacion = funciones.clasificar_semana(total)

        marco = ttk.Frame(self, style="Card.TFrame", padding=20)
        marco.place(relx=0.5, rely=0.03, anchor="n", relwidth=0.94, relheight=0.94)

        ttk.Label(marco,
                  text="📈  Reporte semanal de precipitación",
                  style="Header.TLabel").pack(pady=(0, 14))

        self._crear_tabla(marco)
        self._crear_resumen(marco, total, promedio, clasificacion)

        ttk.Separator(marco, orient="horizontal").pack(fill="x", pady=(10, 8))

        ttk.Button(marco,
                   text="Cerrar",
                   command=self.destroy,
                   style="Danger.TButton").pack(fill="x")

    # ----------------------------------------------------------
    def _crear_tabla(self, padre):
        cols = ("dia", "valor", "barra")
        tabla = ttk.Treeview(padre, columns=cols, show="headings", height=7)

        tabla.heading("dia",   text="Día")
        tabla.heading("valor", text="Precipitación (mm)")
        tabla.heading("barra", text="Representación visual")

        tabla.column("dia",   width=130, anchor="center")
        tabla.column("valor", width=155, anchor="e")
        tabla.column("barra", width=370, anchor="w")

        for i, dia in enumerate(DIAS_SEMANA):
            valor = self._datos[i]
            barra = funciones.generar_barra(valor)
            tabla.insert("", "end", values=(dia, f"{valor:.1f}", barra))

        tabla.pack(fill="x", padx=4, pady=(0, 10))

    # ----------------------------------------------------------
    def _crear_resumen(self, padre, total, promedio, clasificacion):
        """Tres recuadros de resumen alineados horizontalmente."""
        contenedor = ttk.Frame(padre)
        contenedor.pack(fill="x", pady=(4, 0))

        datos = [
            ("💧 Total acumulado", f"{total:.1f} mm"),
            ("📊 Promedio diario", f"{promedio:.1f} mm"),
            ("🏷  Clasificación",  clasificacion),
        ]

        for i, (etiqueta, valor) in enumerate(datos):
            caja = tk.Frame(contenedor, bg="#e8f5e9", bd=1, relief="solid")
            caja.grid(row=0, column=i, sticky="nsew", padx=6, pady=2)
            contenedor.columnconfigure(i, weight=1)

            tk.Label(caja,
                     text=etiqueta,
                     bg="#e8f5e9",
                     fg="#388e3c",
                     font=("Segoe UI", 9)).pack(pady=(8, 2), padx=10)

            tk.Label(caja,
                     text=valor,
                     bg="#e8f5e9",
                     fg=FG_TITULO,
                     font=("Segoe UI", 12, "bold"),
                     wraplength=200,
                     justify="center").pack(pady=(0, 8), padx=10)
