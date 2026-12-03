import tkinter as tk
from tkinter import ttk

from views.musteri.musteri_rezervasyon_sekmesi import MusteriRezervasyonMixin
from views.musteri.musteri_sorgu_sekmesi import MusteriSorgulamaMixin
from views.theme import TEMA, buton_olustur, tema_uygula


class MusteriPaneli(tk.Frame, MusteriRezervasyonMixin, MusteriSorgulamaMixin):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=TEMA["bg"])
        self.controller = controller
        tema_uygula(self.winfo_toplevel())

        # Üst Başlık Alanı
        ust_bar = tk.Frame(self, bg=TEMA["bg"], padx=16, pady=8)
        ust_bar.pack(fill="x")

        tk.Label(
            ust_bar,
            text="Müşteri Paneli",
            bg=TEMA["bg"],
            fg=TEMA["text"],
            font=TEMA["font_title"],
            anchor="w",
        ).pack(side="left")

        tk.Label(
            ust_bar,
            text="Oda arama, rezervasyon ve sorgulama işlemleri",
            bg=TEMA["bg"],
            fg=TEMA["muted"],
            font=TEMA["font_body"],
        ).pack(side="left", padx=(10, 0), pady=(4, 0))

        # Sekmeli Yapı (Notebook)
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill="both", expand=True, padx=16, pady=(0, 4))

        # Sekme 1: Oda Arama ve Rezervasyon Yapma
        self.sekme_rez_yap = ttk.Frame(self.notebook)
        self.notebook.add(self.sekme_rez_yap, text="  Oda Arama & Rezervasyon  ")
        self.rezervasyon_yap_arayuzu_kur()

        # Sekme 2: Rezervasyon Sorgulama & İptal
        self.sekme_sorgula = ttk.Frame(self.notebook)
        self.notebook.add(self.sekme_sorgula, text="  Rezervasyon Sorgula & İptal  ")
        self.sorgulama_arayuzu_kur()

        # Alt Bar
        alt_bar = tk.Frame(self, bg=TEMA["bg"], padx=16, pady=6)
        alt_bar.pack(fill="x")

        btn_geri = buton_olustur(
            alt_bar,
            metin="← Ana Menüye Dön",
            komut=lambda: controller.show_frame("AnaGirisSayfasi"),
            bg_renk="#E2E8F0",
            hover_renk="#CBD5E1",
            fg_renk=TEMA["text"],
            padx=14,
            pady=6,
        )
        btn_geri.pack(side="left")