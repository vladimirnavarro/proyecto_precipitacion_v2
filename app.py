# ============================================================
#  MÓDULO: app.py
#  Ventana principal: menú y coordinación entre vistas
# ============================================================

import tkinter as tk
from tkinter import ttk

import estilos
from estilos import BG_VENTANA, BG_CARD, FG_TITULO, FG_SUBTIT
from vista_registro   import VentanaRegistro
from vista_resultados import VentanaResultados
from vista_info       import VentanaRangos, VentanaInstrucciones


class RegistroPrecipitacionApp(tk.Tk):
    """Ventana raíz. Solo muestra el menú y abre las vistas secundarias."""

    def __init__(self):
        super().__init__()
        self.title("Registro de Precipitación Semanal")
        self.geometry("760x620")
        self.resizable(False, False)
        self.configure(bg=BG_VENTANA)

        estilos.aplicar_estilos(self)
        self._crear_encabezado()
        self._crear_menu()

    # ----------------------------------------------------------
    def _crear_encabezado(self):
        enc = ttk.Frame(self, style="Card.TFrame", padding=20)
        enc.place(relx=0.5, y=24, anchor="n", relwidth=0.92)

        ttk.Label(enc,
                  text="🌿  Sistema de Registro de Precipitación Semanal",
                  style="Header.TLabel").pack(pady=(0, 6))

        ttk.Label(enc,
                  text="Estación de Monitoreo Ambiental  ·  Ingrese datos y vea el análisis de la semana",
                  style="Subheader.TLabel",
                  wraplength=680,
                  justify="center").pack()

    # ----------------------------------------------------------
    def _crear_menu(self):
        tarjeta = ttk.Frame(self, style="Card.TFrame", padding=24)
        tarjeta.place(relx=0.5, rely=0.34, anchor="n", relwidth=0.92, relheight=0.60)

        ttk.Button(tarjeta,
                   text="📋  Registrar precipitación de la semana",
                   command=self._abrir_registro).pack(fill="x", pady=8)

        ttk.Button(tarjeta,
                   text="📊  Ver rangos de clasificación",
                   command=self._abrir_rangos).pack(fill="x", pady=8)

        ttk.Button(tarjeta,
                   text="ℹ️  Instrucciones de uso",
                   command=self._abrir_instrucciones).pack(fill="x", pady=8)

        # Separador visual antes del botón de salir
        ttk.Separator(tarjeta, orient="horizontal").pack(fill="x", pady=(16, 8))

        ttk.Button(tarjeta,
                   text="Salir",
                   command=self.destroy,
                   style="Danger.TButton").pack(fill="x")

    # ----------------------------------------------------------
    def _abrir_registro(self):
        VentanaRegistro(self, callback_resultados=self._abrir_resultados)

    def _abrir_resultados(self, precipitaciones: list[float]):
        VentanaResultados(self, precipitaciones)

    def _abrir_rangos(self):
        VentanaRangos(self)

    def _abrir_instrucciones(self):
        VentanaInstrucciones(self)
