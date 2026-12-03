import tkinter as tk
from tkinter import ttk

from core.database import FileManager
from views.theme import TEMA, buton_olustur, girdi_olustur, kart_olustur


class MusteriYonetimiMixin:
    """Yönetici panelinin Müşteriler sekmesine ait fonksiyonlar ve arayüz"""

    def musteri_yonetimi_arayuzu_kur(self):
        arama_kart, arama_ic = kart_olustur(self.sekme_musteri, baslik="Müşteri Arama", padx=14, pady=8)
        arama_kart.pack(fill="x", padx=14, pady=(8, 5))

        search_frame = tk.Frame(arama_ic, bg=TEMA["card"])
        search_frame.pack(fill="x")

        tk.Label(
            search_frame,
            text="Müşteri Ara:",
            bg=TEMA["card"],
            fg=TEMA["text"],
            font=TEMA["font_bold"],
        ).pack(side="left", padx=(0, 8))

        self.ent_musteri_arama = girdi_olustur(search_frame, width=26)
        self.ent_musteri_arama.pack(side="left", padx=(0, 8))
        self.ent_musteri_arama.bind("<KeyRelease>", self.musterileri_ara)

        btn_temizle = buton_olustur(
            search_frame,
            metin="Sıfırla",
            komut=self.musterileri_yukle,
            bg_renk="#E2E8F0",
            hover_renk="#CBD5E1",
            fg_renk=TEMA["text"],
            padx=12,
            pady=5,
        )
        btn_temizle.pack(side="left")

        tablo_kart, tablo_ic = kart_olustur(self.sekme_musteri, baslik="Kayıtlı Müşteriler", padx=14, pady=8)
        tablo_kart.pack(fill="both", expand=True, padx=14, pady=(5, 8))

        columns = ("ad_soyad", "telefon", "rez_no", "room_no", "giris", "cikis")
        self.tree_musteri = ttk.Treeview(
            tablo_ic,
            columns=columns,
            show="headings",
            height=8,
            style="Modern.Treeview",
        )

        self.tree_musteri.heading("ad_soyad", text="Ad Soyad")
        self.tree_musteri.heading("telefon", text="Telefon Numarası")
        self.tree_musteri.heading("rez_no", text="Rezervasyon No")
        self.tree_musteri.heading("room_no", text="Oda No")
        self.tree_musteri.heading("giris", text="Giriş Tarihi")
        self.tree_musteri.heading("cikis", text="Çıkış Tarihi")

        self.tree_musteri.column("ad_soyad", width=150, anchor="w")
        self.tree_musteri.column("telefon", width=125, anchor="center")
        self.tree_musteri.column("rez_no", width=105, anchor="center")
        self.tree_musteri.column("room_no", width=75, anchor="center")
        self.tree_musteri.column("giris", width=105, anchor="center")
        self.tree_musteri.column("cikis", width=105, anchor="center")

        scrollbar = ttk.Scrollbar(tablo_ic, orient="vertical", command=self.tree_musteri.yview)
        self.tree_musteri.configure(yscrollcommand=scrollbar.set)
        self.tree_musteri.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    def musterileri_yukle(self):
        self.ent_musteri_arama.delete(0, tk.END)
        for item in self.tree_musteri.get_children():
            self.tree_musteri.delete(item)
        reservations = FileManager.load_reservations()
        for rez in reservations:
            self.tree_musteri.insert(
                "",
                "end",
                values=(
                    rez["ad_soyad"],
                    rez["telefon"],
                    rez["rez_no"],
                    rez["room_no"],
                    rez["giris_tarihi"],
                    rez["cikis_tarihi"],
                ),
            )

    def musterileri_ara(self, event=None):
        arama = self.ent_musteri_arama.get().strip().lower()
        for item in self.tree_musteri.get_children():
            self.tree_musteri.delete(item)
        reservations = FileManager.load_reservations()
        for rez in reservations:
            if (
                arama in str(rez["rez_no"]).lower()
                or arama in str(rez["ad_soyad"]).lower()
                or arama in str(rez["telefon"]).lower()
                or arama in str(rez["room_no"]).lower()
            ):
                self.tree_musteri.insert(
                    "",
                    "end",
                    values=(
                        rez["ad_soyad"],
                        rez["telefon"],
                        rez["rez_no"],
                        rez["room_no"],
                        rez["giris_tarihi"],
                        rez["cikis_tarihi"],
                    ),
                )