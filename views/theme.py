import tkinter as tk
from tkinter import ttk

TEMA = {
    "bg": "#F1F5F9",
    "card": "#FFFFFF",
    "card_alt": "#F8FAFC",
    "border": "#CBD5E1",
    "border_light": "#E2E8F0",
    "text": "#0F172A",
    "muted": "#64748B",
    "primary": "#2563EB",
    "primary_hover": "#1D4ED8",
    "secondary": "#0D9488",
    "secondary_hover": "#0F766E",
    "danger": "#DC2626",
    "danger_hover": "#B91C1C",
    "success": "#15803D",
    "font_title": ("Segoe UI", 17, "bold"),
    "font_section": ("Segoe UI", 10, "bold"),
    "font_body": ("Segoe UI", 10),
    "font_bold": ("Segoe UI", 10, "bold"),
    "font_btn": ("Segoe UI", 10, "bold"),
}


def tema_uygula(root):
    style = ttk.Style(root)
    style.theme_use("clam")

    style.configure("TFrame", background=TEMA["bg"])
    style.configure("Card.TFrame", background=TEMA["card"])

    style.configure(
        "TNotebook",
        background=TEMA["bg"],
        borderwidth=0,
        tabmargins=[0, 4, 0, 0],
    )
    style.configure(
        "TNotebook.Tab",
        padding=[16, 9],
        font=TEMA["font_btn"],
        background="#E2E8F0",
        foreground=TEMA["muted"],
        borderwidth=0,
    )
    style.map(
        "TNotebook.Tab",
        background=[("selected", TEMA["primary"]), ("active", "#CBD5E1")],
        foreground=[("selected", "#FFFFFF"), ("active", TEMA["text"])],
    )

    style.configure(
        "Modern.Treeview",
        background=TEMA["card"],
        foreground=TEMA["text"],
        fieldbackground=TEMA["card"],
        bordercolor=TEMA["border_light"],
        rowheight=30,
        font=TEMA["font_body"],
    )
    style.configure(
        "Modern.Treeview.Heading",
        background="#E2E8F0",
        foreground=TEMA["text"],
        font=TEMA["font_bold"],
        relief="flat",
        padding=[6, 6],
    )
    style.map(
        "Modern.Treeview",
        background=[("selected", "#DBEAFE")],
        foreground=[("selected", TEMA["primary"])],
    )
    style.map(
        "Modern.Treeview.Heading",
        background=[("active", "#CBD5E1")],
    )


def buton_olustur(parent, metin, komut, bg_renk, hover_renk, fg_renk="#FFFFFF", font=None, padx=16, pady=8, width=None):
    kwargs = dict(
        text=metin,
        command=komut,
        bg=bg_renk,
        fg=fg_renk,
        activebackground=hover_renk,
        activeforeground=fg_renk,
        font=font or TEMA["font_btn"],
        relief="flat",
        bd=0,
        cursor="hand2",
        padx=padx,
        pady=pady,
    )
    if width is not None:
        kwargs["width"] = width

    btn = tk.Button(parent, **kwargs)
    btn.bind("<Enter>", lambda _e: btn.configure(bg=hover_renk))
    btn.bind("<Leave>", lambda _e: btn.configure(bg=bg_renk))
    return btn


def kart_olustur(parent, baslik=None, padx=16, pady=12):
    dis_kart = tk.Frame(
        parent,
        bg=TEMA["card"],
        highlightbackground=TEMA["border_light"],
        highlightthickness=1,
    )
    ic_kutu = tk.Frame(dis_kart, bg=TEMA["card"], padx=padx, pady=pady)
    ic_kutu.pack(fill="both", expand=True)

    if baslik:
        lbl_baslik = tk.Label(
            ic_kutu,
            text=baslik,
            bg=TEMA["card"],
            fg=TEMA["text"],
            font=TEMA["font_section"],
            anchor="w",
        )
        lbl_baslik.pack(fill="x", pady=(0, 10))

        ayirac = tk.Frame(ic_kutu, bg=TEMA["border_light"], height=1)
        ayirac.pack(fill="x", pady=(0, 10))

    return dis_kart, ic_kutu


def girdi_olustur(parent, width=16):
    return tk.Entry(
        parent,
        width=width,
        font=TEMA["font_body"],
        bg=TEMA["card_alt"],
        fg=TEMA["text"],
        insertbackground=TEMA["text"],
        relief="solid",
        bd=1,
        highlightthickness=1,
        highlightcolor=TEMA["primary"],
        highlightbackground=TEMA["border"],
    )