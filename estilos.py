# ============================================================
#  MÓDULO: estilos.py
#  Paleta verde ambiental — coherente en todas las ventanas
# ============================================================

from tkinter import ttk

# ── Paleta de colores ────────────────────────────────────────
BG_VENTANA  = "#f0f7f0"   # fondo de todas las ventanas
BG_CARD     = "#ffffff"   # fondo de tarjetas/marcos
BG_TABLE    = "#f5fbf5"   # fondo de filas en Treeview
BG_ENTRY    = "#f5fbf5"   # fondo de campos de entrada
BG_LABEL    = "#ffffff"   # fondo de labels dentro de cards

FG_TITULO   = "#1b5e20"   # verde oscuro — títulos principales
FG_SUBTIT   = "#388e3c"   # verde medio — subtítulos
FG_TEXTO    = "#2e7d32"   # verde estándar — texto general
FG_ACENTO   = "#33691e"   # verde oliva — énfasis / negrita

BTN_BG      = "#2e7d32"   # fondo botón principal
BTN_FG      = "#ffffff"   # texto botón principal
BTN_HOVER   = "#1b5e20"   # hover botón principal
BTN_DANGER  = "#c62828"   # color texto "Salir / Cerrar"

TH_BG       = "#c8e6c9"   # encabezado de tabla
TH_FG       = "#1b5e20"   # texto encabezado tabla
BORDE_CARD  = "#a5d6a7"   # borde de las tarjetas
# ────────────────────────────────────────────────────────────


def aplicar_estilos(ventana):
    """
    Aplica el tema visual a toda la aplicación.
    Recibe la ventana raíz (tk.Tk) para asociar el Style.
    """
    estilo = ttk.Style(ventana)
    estilo.theme_use("clam")

    # Labels base — heredan BG_CARD cuando están dentro de un Card.TFrame
    estilo.configure("TLabel",
                     background=BG_CARD,
                     font=("Segoe UI", 11),
                     foreground=FG_TEXTO)

    estilo.configure("Header.TLabel",
                     background=BG_CARD,
                     font=("Segoe UI", 17, "bold"),
                     foreground=FG_TITULO)

    estilo.configure("Subheader.TLabel",
                     background=BG_CARD,
                     font=("Segoe UI", 11),
                     foreground=FG_SUBTIT)

    estilo.configure("Bold.TLabel",
                     background=BG_CARD,
                     font=("Segoe UI", 11, "bold"),
                     foreground=FG_ACENTO)

    # Botón principal
    estilo.configure("TButton",
                     font=("Segoe UI", 11),
                     padding=10,
                     background=BTN_BG,
                     foreground=BTN_FG,
                     borderwidth=0,
                     relief="flat")
    estilo.map("TButton",
               background=[("active", BTN_HOVER), ("pressed", BTN_HOVER)],
               foreground=[("active", BTN_FG)])

    # Botón de acción destructiva (Salir / Cerrar)
    estilo.configure("Danger.TButton",
                     font=("Segoe UI", 11),
                     padding=10,
                     background="#ffebee",
                     foreground=BTN_DANGER,
                     borderwidth=0,
                     relief="flat")
    estilo.map("Danger.TButton",
               background=[("active", "#ffcdd2"), ("pressed", "#ef9a9a")],
               foreground=[("active", BTN_DANGER)])

    # Tarjeta / marco contenedor
    estilo.configure("Card.TFrame",
                     background=BG_CARD,
                     relief="groove",
                     borderwidth=2)

    # Frame neutro (sin borde)
    estilo.configure("TFrame",
                     background=BG_CARD)

    # Treeview (tablas)
    estilo.configure("Treeview",
                     background=BG_TABLE,
                     fieldbackground=BG_TABLE,
                     foreground=FG_TEXTO,
                     font=("Segoe UI", 11),
                     rowheight=28)

    estilo.configure("Treeview.Heading",
                     font=("Segoe UI", 11, "bold"),
                     background=TH_BG,
                     foreground=TH_FG,
                     relief="flat")

    estilo.map("Treeview",
               background=[("selected", "#a5d6a7")],
               foreground=[("selected", FG_TITULO)])

    # Entry (campos de texto)
    estilo.configure("TEntry",
                     fieldbackground=BG_ENTRY,
                     foreground=FG_TEXTO,
                     insertcolor=FG_TEXTO,
                     borderwidth=1,
                     relief="solid")
