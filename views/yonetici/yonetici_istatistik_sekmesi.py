from collections import Counter
import tkinter as tk
from tkinter import ttk

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

from core.database import FileManager
from views.theme import TEMA, buton_olustur, kart_olustur


class IstatistikMixin:
    """Yönetici panelinin Gelir ve İstatistikler sekmesine ait fonksiyonlar ve arayüz"""

    def gelir_istatistik_arayuzu_kur(self):
        # 1. En Üst: Finansal ve Rezervasyon Özet Raporu
        ozet_kart, ozet_ic = kart_olustur(
            self.sekme_istatistik, baslik="Finansal ve Rezervasyon Özet Raporu", padx=12, pady=4
        )
        ozet_kart.pack(fill="x", padx=12, pady=(4, 3))

        ozet_satir = tk.Frame(ozet_ic, bg=TEMA["card"])
        ozet_satir.pack(fill="x")

        self.lbl_ist_toplam_rez = tk.Label(
            ozet_satir, text="Toplam Rezervasyon: 0", bg=TEMA["card"], fg=TEMA["text"], font=TEMA["font_bold"]
        )
        self.lbl_ist_toplam_rez.grid(row=0, column=0, padx=(0, 16), pady=1, sticky="w")

        self.lbl_ist_aktif_rez = tk.Label(
            ozet_satir, text="Aktif Rezervasyon: 0", bg=TEMA["card"], fg=TEMA["success"], font=TEMA["font_bold"]
        )
        self.lbl_ist_aktif_rez.grid(row=0, column=1, padx=(0, 16), pady=1, sticky="w")

        self.lbl_ist_iptal_rez = tk.Label(
            ozet_satir, text="İptal Rezervasyon: 0", bg=TEMA["card"], fg=TEMA["danger"], font=TEMA["font_bold"]
        )
        self.lbl_ist_iptal_rez.grid(row=0, column=2, padx=(0, 16), pady=1, sticky="w")

        self.lbl_ist_net_gelir = tk.Label(
            ozet_satir, text="Net Toplam Gelir: 0 TL", bg=TEMA["card"], fg=TEMA["primary"], font=("Segoe UI", 11, "bold")
        )
        self.lbl_ist_net_gelir.grid(row=0, column=3, pady=1, sticky="w")

        # 2. İkinci Satır: Öne Çıkan Bilgiler
        tercih_kart, tercih_ic = kart_olustur(
            self.sekme_istatistik, baslik="Öne Çıkan Bilgiler", padx=12, pady=4
        )
        tercih_kart.pack(fill="x", padx=12, pady=3)

        tercih_satir = tk.Frame(tercih_ic, bg=TEMA["card"])
        tercih_satir.pack(fill="x")

        self.lbl_en_cok_oda_tipi = tk.Label(
            tercih_satir,
            text="En Çok Tercih Edilen Oda Tipi: -",
            bg=TEMA["card"],
            fg=TEMA["text"],
            font=TEMA["font_body"],
        )
        self.lbl_en_cok_oda_tipi.grid(row=0, column=0, padx=(0, 10), pady=1, sticky="w")

        self.lbl_en_populer_oda = tk.Label(
            tercih_satir,
            text="En Çok Rezervasyon Yapılan Oda No: -",
            bg=TEMA["card"],
            fg=TEMA["text"],
            font=TEMA["font_body"],
        )
        self.lbl_en_populer_oda.grid(row=0, column=1, padx=(0, 10), pady=1, sticky="w")

        btn_ist_yenile = buton_olustur(
            tercih_satir,
            metin="İstatistikleri Yenile",
            komut=self.istatistikleri_guncelle,
            bg_renk=TEMA["secondary"],
            hover_renk=TEMA["secondary_hover"],
            padx=12,
            pady=4,
        )
        btn_ist_yenile.grid(row=0, column=2, pady=1, sticky="e")

        tercih_satir.grid_columnconfigure(0, weight=1)
        tercih_satir.grid_columnconfigure(1, weight=1)
        tercih_satir.grid_columnconfigure(2, weight=0)

        # 3. Alt Alan: Sol Tablolar, Sağ Grafik
        alt_ana_frame = tk.Frame(self.sekme_istatistik, bg=TEMA["bg"])
        alt_ana_frame.pack(fill="both", expand=True, padx=12, pady=(3, 6))

        grafik_kart, self.grafik_gelir_frame = kart_olustur(
            alt_ana_frame, baslik="Aylık Gelir Trend Grafiği", padx=8, pady=4
        )
        grafik_kart.pack(side="right", fill="both", expand=True, padx=(5, 0))

        tablo_container = tk.Frame(alt_ana_frame, bg=TEMA["bg"])
        tablo_container.pack(side="left", fill="both", expand=True, padx=(0, 5))

        tip_kart, tip_ic = kart_olustur(tablo_container, baslik="Oda Türlerine Göre Gelir", padx=8, pady=4)
        tip_kart.pack(fill="both", expand=True, pady=(0, 3))

        cols_tip = ("oda_tipi", "rez_sayisi", "toplam_gelir")
        self.tree_tip_gelir = ttk.Treeview(
            tip_ic, columns=cols_tip, show="headings", height=2, style="Modern.Treeview"
        )
        self.tree_tip_gelir.heading("oda_tipi", text="Oda Türü")
        self.tree_tip_gelir.heading("rez_sayisi", text="Rez. Adet")
        self.tree_tip_gelir.heading("toplam_gelir", text="Gelir (TL)")
        self.tree_tip_gelir.column("oda_tipi", width=115, anchor="w")
        self.tree_tip_gelir.column("rez_sayisi", width=70, anchor="center")
        self.tree_tip_gelir.column("toplam_gelir", width=95, anchor="center")
        self.tree_tip_gelir.pack(fill="both", expand=True)

        aylik_kart, aylik_ic = kart_olustur(tablo_container, baslik="Aylık Gelir Dağılımı", padx=8, pady=4)
        aylik_kart.pack(fill="both", expand=True, pady=(3, 0))

        cols_ay = ("ay", "rez_sayisi", "toplam_gelir")
        self.tree_aylik_gelir = ttk.Treeview(
            aylik_ic, columns=cols_ay, show="headings", height=2, style="Modern.Treeview"
        )
        self.tree_aylik_gelir.heading("ay", text="Ay")
        self.tree_aylik_gelir.heading("rez_sayisi", text="Rez. Adet")
        self.tree_aylik_gelir.heading("toplam_gelir", text="Gelir (TL)")
        self.tree_aylik_gelir.column("ay", width=115, anchor="w")
        self.tree_aylik_gelir.column("rez_sayisi", width=70, anchor="center")
        self.tree_aylik_gelir.column("toplam_gelir", width=95, anchor="center")
        self.tree_aylik_gelir.pack(fill="both", expand=True)

        self.gelir_grafik_ciz([])

    def gelir_grafik_ciz(self, sirali_aylik_liste):
        """Kronolojik olarak sıralanmış aylık gelir verilerini çubuk grafiği olarak çizer"""
        for widget in self.grafik_gelir_frame.winfo_children():
            widget.destroy()

        fig = Figure(figsize=(3.6, 2.4), dpi=88)
        fig.patch.set_facecolor(TEMA["card"])
        ax = fig.add_subplot(111)
        ax.set_facecolor(TEMA["card"])

        if not sirali_aylik_liste:
            aylar = ["Veri Yok"]
            gelirler = [0]
            renk = "#CBD5E1"
        else:
            aylar = [item[0] for item in sirali_aylik_liste]
            gelirler = [item[1]["gelir"] for item in sirali_aylik_liste]
            renk = TEMA["primary"]

        ax.bar(aylar, gelirler, color=renk, width=0.45)
        ax.set_title("Aylık Toplam Gelir (TL)", fontsize=9, fontweight="bold", color=TEMA["text"])
        ax.set_ylabel("Gelir (TL)", fontsize=8, color=TEMA["text"])
        ax.tick_params(axis="x", rotation=20, labelsize=8, colors=TEMA["text"])
        ax.tick_params(axis="y", labelsize=8, colors=TEMA["text"])
        fig.tight_layout(pad=0.6)

        canvas = FigureCanvasTkAgg(fig, master=self.grafik_gelir_frame)
        canvas.draw()
        canvas.get_tk_widget().configure(bg=TEMA["card"])
        canvas.get_tk_widget().pack(fill="both", expand=True)

    def istatistikleri_guncelle(self):
        rooms = FileManager.load_rooms()
        reservations = FileManager.load_reservations()

        aktif_rez_listesi = [r for r in reservations if r.get("status", "Aktif") == "Aktif"]
        iptal_rez_listesi = [r for r in reservations if r.get("status") == "İptal Edildi"]

        toplam_rez_sayisi = len(reservations)
        aktif_rez_sayisi = len(aktif_rez_listesi)
        iptal_rez_sayisi = len(iptal_rez_listesi)
        net_gelir = sum(int(r["toplam_ucret"]) for r in aktif_rez_listesi)

        self.lbl_ist_toplam_rez.config(text=f"Toplam Rezervasyon: {toplam_rez_sayisi}")
        self.lbl_ist_aktif_rez.config(text=f"Aktif Rezervasyon: {aktif_rez_sayisi}")
        self.lbl_ist_iptal_rez.config(text=f"İptal Rezervasyon: {iptal_rez_sayisi}")
        self.lbl_ist_net_gelir.config(text=f"Net Toplam Gelir: {net_gelir} TL")

        room_type_map = {r["room_no"]: r["type"] for r in rooms}

        aktif_oda_tipleri = []
        aktif_oda_nolar = []
        tip_gelir_dict = {tip: {"adet": 0, "gelir": 0} for tip in self.ODA_TIPLERI}
        aylik_gelir_dict = {}

        ay_kodlari = {
            "Ocak": "01",
            "Şubat": "02",
            "Mart": "03",
            "Nisan": "04",
            "Mayıs": "05",
            "Haziran": "06",
            "Temmuz": "07",
            "Ağustos": "08",
            "Eylül": "09",
            "Ekim": "10",
            "Kasım": "11",
            "Aralık": "12",
        }
        ay_isimleri = {v: k for k, v in ay_kodlari.items()}

        for rez in aktif_rez_listesi:
            r_no = rez["room_no"]
            aktif_oda_nolar.append(r_no)
            r_tipi = room_type_map.get(r_no, "Bilinmiyor")
            aktif_oda_tipleri.append(r_tipi)

            if r_tipi in tip_gelir_dict:
                tip_gelir_dict[r_tipi]["adet"] += 1
                tip_gelir_dict[r_tipi]["gelir"] += int(rez["toplam_ucret"])

            giris_tarihi = rez["giris_tarihi"]
            if len(giris_tarihi) >= 10:
                ay_kod = giris_tarihi[3:5]
                yil = giris_tarihi[6:]
                ay_isim = ay_isimleri.get(ay_kod, ay_kod)
                ay_key = f"{ay_isim} {yil}"

                siralama_anahtari = (yil, ay_kod)

                if siralama_anahtari not in aylik_gelir_dict:
                    aylik_gelir_dict[siralama_anahtari] = {"gorunen_ad": ay_key, "adet": 0, "gelir": 0}
                aylik_gelir_dict[siralama_anahtari]["adet"] += 1
                aylik_gelir_dict[siralama_anahtari]["gelir"] += int(rez["toplam_ucret"])

        if aktif_oda_tipleri:
            tip_sayilari = Counter(aktif_oda_tipleri)
            max_adet = tip_sayilari.most_common(1)[0][1]
            en_cok_tipler = [tip for tip, adet in tip_sayilari.items() if adet == max_adet]
            self.lbl_en_cok_oda_tipi.config(text=f"En Çok Tercih Edilen Oda Tipi: {', '.join(en_cok_tipler)}")
        else:
            self.lbl_en_cok_oda_tipi.config(text="En Çok Tercih Edilen Oda Tipi: -")

        if aktif_oda_nolar:
            oda_sayilari = Counter(aktif_oda_nolar)
            max_oda_adet = oda_sayilari.most_common(1)[0][1]
            en_populer_odalar = [str(oda) for oda, adet in oda_sayilari.items() if adet == max_oda_adet]
            self.lbl_en_populer_oda.config(
                text=f"En Çok Rezervasyon Yapılan Oda No: {', '.join(en_populer_odalar)}"
            )
        else:
            self.lbl_en_populer_oda.config(text="En Çok Rezervasyon Yapılan Oda No: -")

        for item in self.tree_tip_gelir.get_children():
            self.tree_tip_gelir.delete(item)

        for tip, veri in tip_gelir_dict.items():
            if veri["adet"] > 0:
                self.tree_tip_gelir.insert("", "end", values=(tip, veri["adet"], f"{veri['gelir']} TL"))

        for item in self.tree_aylik_gelir.get_children():
            self.tree_aylik_gelir.delete(item)

        sirali_aylar = sorted(aylik_gelir_dict.items())

        formatli_aylik_liste = []
        for _anahtar, veri in sirali_aylar:
            gorunen_ad = veri["gorunen_ad"]
            self.tree_aylik_gelir.insert("", "end", values=(gorunen_ad, veri["adet"], f"{veri['gelir']} TL"))
            formatli_aylik_liste.append((gorunen_ad, veri))

        self.gelir_grafik_ciz(formatli_aylik_liste)