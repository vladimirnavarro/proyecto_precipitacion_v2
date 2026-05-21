# ============================================================
#  MÓDULO: vista_registro.py
#  Ventana para ingresar la precipitación de los 7 días
# ============================================================

import tkinter as tk
from tkinter import ttk, messagebox

from estilos import BG_VENTANA, BG_CARD, BG_ENTRY, FG_TEXTO

DIAS_SEMANA = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]


class VentanaRegistro(tk.Toplevel):
    """
    Formulario de ingreso de datos.
    Al confirmar llama a `callback_resultados` con la lista de valores.
    """

    def __init__(self, padre, callback_resultados):
        super().__init__(padre)
        self.title("Registrar precipitación")
        self.geometry("520x540")
        self.resizable(False, False)
        self.configure(bg=BG_VENTANA)

        self._callback = callback_resultados
        self._entradas = {}
        self._construir_ui()

    # ----------------------------------------------------------
    def _construir_ui(self):
        tarjeta = ttk.Frame(self, style="Card.TFrame", padding=24)
        tarjeta.place(relx=0.5, rely=0.03, anchor="n", relwidth=0.92, relheight=0.94)

        ttk.Label(tarjeta,
                  text="🌧  Precipitación diaria en mm",
                  style="Header.TLabel").pack(anchor="center", pady=(0, 4))

        ttk.Label(tarjeta,
                  text="Use punto (.) para decimales — Ejemplo: 12.5",
                  style="Subheader.TLabel").pack(anchor="center", pady=(0, 16))

        ttk.Separator(tarjeta, orient="horizontal").pack(fill="x", pady=(0, 14))

        # Formulario de días
        formulario = ttk.Frame(tarjeta)
        formulario.pack(fill="both", expand=True)
        formulario.columnconfigure(1, weight=1)

        for idx, dia in enumerate(DIAS_SEMANA):
            ttk.Label(formulario,
                      text=f"{dia}",
                      width=12,
                      anchor="w").grid(row=idx, column=0, sticky="w", pady=5, padx=(4, 8))

            entrada = ttk.Entry(formulario, font=("Segoe UI", 11))
            entrada.grid(row=idx, column=1, sticky="ew", pady=5, padx=(0, 4))
            self._entradas[dia] = entrada

        ttk.Separator(tarjeta, orient="horizontal").pack(fill="x", pady=(14, 10))

        ttk.Button(tarjeta,
                   text="✔  Mostrar reporte",
                   command=self._validar_y_enviar).pack(fill="x", pady=(0, 6))

        ttk.Button(tarjeta,
                   text="Cancelar",
                   command=self.destroy,
                   style="Danger.TButton").pack(fill="x")

    # ----------------------------------------------------------
    def _validar_y_enviar(self):
        valores = []
        for dia, entrada in self._entradas.items():
            texto = entrada.get().strip()
            if not texto:
                messagebox.showwarning("Dato faltante",
                                       f"Ingrese el valor de precipitación para {dia}.",
                                       parent=self)
                entrada.focus_set()
                return
            try:
                valor = float(texto)
            except ValueError:
                messagebox.showwarning("Valor inválido",
                                       f"El valor de {dia} debe ser un número.\nEjemplo: 8.2",
                                       parent=self)
                entrada.focus_set()
                return
            if valor < 0:
                messagebox.showwarning("Valor negativo",
                                       f"La precipitación no puede ser negativa\npara {dia}.",
                                       parent=self)
                entrada.focus_set()
                return
            valores.append(valor)

        self._callback(valores)
