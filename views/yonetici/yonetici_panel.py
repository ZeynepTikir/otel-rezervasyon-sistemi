import tkinter as tk
from tkinter import messagebox, ttk

from core.messages import HataMesajlari
from views.theme import TEMA, buton_olustur, girdi_olustur
from views.yonetici.yonetici_durum_sekmesi import OtelDurumuMixin
from views.yonetici.yonetici_istatistik_sekmesi import IstatistikMixin
from views.yonetici.yonetici_musteri_sekmesi import MusteriYonetimiMixin
from views.yonetici.yonetici_oda_sekmesi import OdaYonetimiMixin
from views.yonetici.yonetici_rezervasyon_sekmesi import RezervasyonYonetimiMixin


class YoneticiGirisSayfasi(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=TEMA["bg"])
        self.controller = controller

        kart = tk.Frame(
            self,
            bg=TEMA["card"],
            highlightbackground=TEMA["border_light"],
            highlightthickness=1,
            padx=36,
            pady=30,
        )
        kart.place(relx=0.5, rely=0.5, anchor="center")

        lbl_baslik = tk.Label(
            kart,
            text="Yönetici Giriş Ekranı",
            bg=TEMA["card"],
            fg=TEMA["text"],
            font=("Segoe UI", 17, "bold"),
        )
        lbl_baslik.pack()

        tk.Label(
            kart,
            text="Yönetim paneline erişmek için giriş yapın.",
            bg=TEMA["card"],
            fg=TEMA["muted"],
            font=TEMA["font_body"],
        ).pack(pady=(4, 18))

        form_frame = tk.Frame(kart, bg=TEMA["card"])
        form_frame.pack(pady=(0, 14))

        tk.Label(
            form_frame,
            text="Kullanıcı Adı:",
            bg=TEMA["card"],
            fg=TEMA["text"],
            font=TEMA["font_bold"],
        ).grid(row=0, column=0, padx=(0, 8), pady=7, sticky="e")

        self.entry_kadi = girdi_olustur(form_frame, width=20)
        self.entry_kadi.grid(row=0, column=1, pady=7)

        tk.Label(
            form_frame,
            text="Şifre:",
            bg=TEMA["card"],
            fg=TEMA["text"],
            font=TEMA["font_bold"],
        ).grid(row=1, column=0, padx=(0, 8), pady=7, sticky="e")

        self.entry_sifre = girdi_olustur(form_frame, width=20)
        self.entry_sifre.configure(show="*")
        self.entry_sifre.grid(row=1, column=1, pady=7)

        btn_giris = buton_olustur(
            kart,
            metin="Giriş Yap",
            komut=self.giris_kontrol,
            bg_renk=TEMA["primary"],
            hover_renk=TEMA["primary_hover"],
            font=TEMA["font_btn"],
            padx=16,
            pady=8,
            width=18,
        )
        btn_giris.pack(pady=(4, 8))

        btn_geri = buton_olustur(
            kart,
            metin="← Ana Menüye Dön",
            komut=lambda: controller.show_frame("AnaGirisSayfasi"),
            bg_renk="#E2E8F0",
            hover_renk="#CBD5E1",
            fg_renk=TEMA["text"],
            font=TEMA["font_body"],
            padx=16,
            pady=7,
            width=18,
        )
        btn_geri.pack()

    def giris_kontrol(self):
        kadi = self.entry_kadi.get().strip()
        sifre = self.entry_sifre.get().strip()

        if kadi == "admin" and sifre == "1234":
            self.entry_kadi.delete(0, tk.END)
            self.entry_sifre.delete(0, tk.END)
            self.controller.show_frame("YoneticiPaneli")
        else:
            messagebox.showerror("Hata", HataMesajlari.GIRIS_HATALI)


class YoneticiPaneli(
    tk.Frame,
    OdaYonetimiMixin,
    RezervasyonYonetimiMixin,
    MusteriYonetimiMixin,
    OtelDurumuMixin,
    IstatistikMixin,
):
    ODA_TIPLERI = ["Tek Kişilik", "Çift Kişilik", "Aile Odası", "Suit", "King Suit", "Deluxe"]

    def __init__(self, parent, controller):
        super().__init__(parent, bg=TEMA["bg"])
        self.controller = controller

        ust_bar = tk.Frame(self, bg=TEMA["bg"], padx=16, pady=8)
        ust_bar.pack(fill="x")

        tk.Label(
            ust_bar,
            text="Yönetici (Admin) Paneli",
            bg=TEMA["bg"],
            fg=TEMA["text"],
            font=TEMA["font_title"],
            anchor="w",
        ).pack(side="left")

        tk.Label(
            ust_bar,
            text="Meridyen Otel operasyon ve raporlama ekranı",
            bg=TEMA["bg"],
            fg=TEMA["muted"],
            font=TEMA["font_body"],
        ).pack(side="left", padx=(10, 0), pady=(4, 0))

        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill="both", expand=True, padx=16, pady=(0, 4))

        # Sekme 1: Otel Durumu Özeti
        self.sekme_durum = ttk.Frame(self.notebook)
        self.notebook.add(self.sekme_durum, text="  Otel Durumu Özeti  ")
        self.otel_durumu_arayuzu_kur()
        self.otel_durumu_verilerini_yukle()

        # Sekme 2: Gelir ve İstatistikler
        self.sekme_istatistik = ttk.Frame(self.notebook)
        self.notebook.add(self.sekme_istatistik, text="  Gelir ve İstatistikler  ")
        self.gelir_istatistik_arayuzu_kur()
        self.istatistikleri_guncelle()

        # Sekme 3: Oda Yönetimi
        self.sekme_oda = ttk.Frame(self.notebook)
        self.notebook.add(self.sekme_oda, text="  Oda Yönetimi  ")
        self.oda_yonetimi_arayuzu_kur()
        self.odalari_yukle()

        # Sekme 4: Rezervasyon Yönetimi
        self.sekme_rez = ttk.Frame(self.notebook)
        self.notebook.add(self.sekme_rez, text="  Rezervasyonlar  ")
        self.rezervasyon_yonetimi_arayuzu_kur()
        self.rezervasyonlari_yukle()

        # Sekme 5: Müşteri Yönetimi
        self.sekme_musteri = ttk.Frame(self.notebook)
        self.notebook.add(self.sekme_musteri, text="  Müşteriler  ")
        self.musteri_yonetimi_arayuzu_kur()
        self.musterileri_yukle()

        alt_bar = tk.Frame(self, bg=TEMA["bg"], padx=16, pady=6)
        alt_bar.pack(fill="x")

        btn_cikis = buton_olustur(
            alt_bar,
            metin="Oturumu Kapat / Ana Menü",
            komut=lambda: controller.show_frame("AnaGirisSayfasi"),
            bg_renk=TEMA["danger"],
            hover_renk=TEMA["danger_hover"],
            padx=14,
            pady=6,
        )
        btn_cikis.pack(side="left")