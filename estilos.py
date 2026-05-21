from tkinter import ttk

BG_VENTANA  = "#f0f7f0"
BG_CARD     = "#ffffff"
BG_TABLE    = "#f5fbf5"
BG_ENTRY    = "#f5fbf5"
BG_LABEL    = "#ffffff"
FG_TITULO   = "#1b5e20"
FG_SUBTIT   = "#388e3c"
FG_TEXTO    = "#2e7d32"
FG_ACENTO   = "#33691e"
BTN_BG      = "#2e7d32"
BTN_FG      = "#ffffff"
BTN_HOVER   = "#1b5e20"
BTN_DANGER  = "#c62828"
TH_BG       = "#c8e6c9"
TH_FG       = "#1b5e20"
BORDE_CARD  = "#a5d6a7"


def aplicar_estilos(ventana):
    estilo = ttk.Style(ventana)
    estilo.theme_use("clam")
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
    estilo.configure("Card.TFrame",
                     background=BG_CARD,
                     relief="groove",
                     borderwidth=2)
    estilo.configure("TFrame",
                     background=BG_CARD)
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
    estilo.configure("TEntry",
                     fieldbackground=BG_ENTRY,
                     foreground=FG_TEXTO,
                     insertcolor=FG_TEXTO,
                     borderwidth=1,
                     relief="solid")
