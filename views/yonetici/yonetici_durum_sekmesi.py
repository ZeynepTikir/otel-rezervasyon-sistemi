import tkinter as tk
from tkinter import messagebox, ttk

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

from core.database import FileManager
from core.helpers import tarih_dönüştür
from core.messages import HataMesajlari
from views.theme import TEMA, buton_olustur, girdi_olustur, kart_olustur


class OtelDurumuMixin:
    """Yönetici panelinin Otel Durumu Özeti sekmesine ait fonksiyonlar ve arayüz"""

    def otel_durumu_verilerini_yukle(self):
        """Yönetici paneli açıldığında genel otel durumu özet verilerini günceller"""
        rooms = FileManager.load_rooms()
        reservations = FileManager.load_reservations()

        toplam_oda = len(rooms)
        aktif_rez_listesi = [r for r in reservations if r.get("status", "Aktif") == "Aktif"]

        toplam_musteri = len(set(r.get("telefon") for r in aktif_rez_listesi if "telefon" in r))
        toplam_gelir = sum(
            int(r.get("toplam_ucret", 0)) for r in aktif_rez_listesi if str(r.get("toplam_ucret", 0)).isdigit()
        )

        self.lbl_toplam_oda.config(text=f"Toplam Oda: {toplam_oda}")
        self.lbl_aktif_rez.config(text=f"Aktif Rezervasyon: {len(aktif_rez_listesi)}")
        self.lbl_toplam_musteri.config(text=f"Toplam Müşteri: {toplam_musteri}")
        self.lbl_toplam_gelir.config(text=f"Toplam Gelir: {toplam_gelir} TL")

    def otel_durumu_arayuzu_kur(self):
        ozet_kart, ozet_ic = kart_olustur(self.sekme_durum, baslik="Genel Otel Durumu", padx=12, pady=4)
        ozet_kart.pack(fill="x", padx=12, pady=(4, 3))

        ozet_satir = tk.Frame(ozet_ic, bg=TEMA["card"])
        ozet_satir.pack(fill="x")

        self.lbl_toplam_oda = tk.Label(
            ozet_satir, text="Toplam Oda: 0", bg=TEMA["card"], fg=TEMA["text"], font=TEMA["font_bold"]
        )
        self.lbl_toplam_oda.grid(row=0, column=0, padx=(0, 18), pady=1, sticky="w")

        self.lbl_aktif_rez = tk.Label(
            ozet_satir, text="Aktif Rezervasyon: 0", bg=TEMA["card"], fg=TEMA["text"], font=TEMA["font_bold"]
        )
        self.lbl_aktif_rez.grid(row=0, column=1, padx=(0, 18), pady=1, sticky="w")

        self.lbl_toplam_musteri = tk.Label(
            ozet_satir, text="Toplam Müşteri: 0", bg=TEMA["card"], fg=TEMA["text"], font=TEMA["font_bold"]
        )
        self.lbl_toplam_musteri.grid(row=0, column=2, padx=(0, 18), pady=1, sticky="w")

        self.lbl_toplam_gelir = tk.Label(
            ozet_satir, text="Toplam Gelir: 0 TL", bg=TEMA["card"], fg=TEMA["success"], font=TEMA["font_bold"]
        )
        self.lbl_toplam_gelir.grid(row=0, column=3, pady=1, sticky="w")

        sorgu_kart, sorgu_ic = kart_olustur(
            self.sekme_durum, baslik="Tarih Bazlı Doluluk ve Oda Durumu Sorgula", padx=12, pady=4
        )
        sorgu_kart.pack(fill="x", padx=12, pady=3)

        sorgu_satir = tk.Frame(sorgu_ic, bg=TEMA["card"])
        sorgu_satir.pack(fill="x")

        tk.Label(
            sorgu_satir, text="Tarih (GG.AA.YYYY):", bg=TEMA["card"], fg=TEMA["text"], font=TEMA["font_bold"]
        ).grid(row=0, column=0, padx=(0, 6), pady=1, sticky="w")

        self.ent_sorgu_tarih = girdi_olustur(sorgu_satir, width=14)
        self.ent_sorgu_tarih.grid(row=0, column=1, padx=(0, 10), pady=1)

        btn_sorgula = buton_olustur(
            sorgu_satir,
            metin="Durumu Sorgula",
            komut=self.tarih_bazli_durum_sorgula,
            bg_renk=TEMA["primary"],
            hover_renk=TEMA["primary_hover"],
            padx=12,
            pady=4,
        )
        btn_sorgula.grid(row=0, column=2, padx=(0, 14), pady=1)

        self.lbl_doluluk_orani = tk.Label(
            sorgu_satir, text="Doluluk Oranı: -", bg=TEMA["card"], fg=TEMA["danger"], font=TEMA["font_bold"]
        )
        self.lbl_doluluk_orani.grid(row=0, column=3, pady=1)

        icerik_frame = tk.Frame(self.sekme_durum, bg=TEMA["bg"])
        icerik_frame.pack(fill="both", expand=True, padx=12, pady=(3, 6))

        tablolar_frame = tk.Frame(icerik_frame, bg=TEMA["bg"])
        tablolar_frame.pack(side="left", fill="both", expand=True, padx=(0, 5))

        dolu_kart, dolu_ic = kart_olustur(tablolar_frame, baslik="Dolu Odalar ve Konaklayan Müşteriler", padx=8, pady=4)
        dolu_kart.pack(fill="both", expand=True, pady=(0, 3))

        dolu_cols = ("room_no", "type", "musteri", "cikis")
        self.tree_dolu = ttk.Treeview(dolu_ic, columns=dolu_cols, show="headings", height=2, style="Modern.Treeview")
        self.tree_dolu.heading("room_no", text="Oda No")
        self.tree_dolu.heading("type", text="Tip")
        self.tree_dolu.heading("musteri", text="Müşteri")
        self.tree_dolu.heading("cikis", text="Çıkış Tarihi")
        self.tree_dolu.column("room_no", width=55, anchor="center")
        self.tree_dolu.column("type", width=80, anchor="center")
        self.tree_dolu.column("musteri", width=105, anchor="w")
        self.tree_dolu.column("cikis", width=75, anchor="center")
        self.tree_dolu.pack(fill="both", expand=True)

        bos_kart, bos_ic = kart_olustur(tablolar_frame, baslik="Boş Odalar", padx=8, pady=4)
        bos_kart.pack(fill="both", expand=True, pady=(3, 0))

        bos_cols = ("room_no", "type", "capacity", "price")
        self.tree_bos = ttk.Treeview(bos_ic, columns=bos_cols, show="headings", height=2, style="Modern.Treeview")
        self.tree_bos.heading("room_no", text="Oda No")
        self.tree_bos.heading("type", text="Tip")
        self.tree_bos.heading("capacity", text="Kapasite")
        self.tree_bos.heading("price", text="Fiyat")
        self.tree_bos.column("room_no", width=55, anchor="center")
        self.tree_bos.column("type", width=90, anchor="center")
        self.tree_bos.column("capacity", width=65, anchor="center")
        self.tree_bos.column("price", width=65, anchor="center")
        self.tree_bos.pack(fill="both", expand=True)

        grafik_kart, self.grafik_frame = kart_olustur(
            icerik_frame, baslik="Doluluk Oranı Grafiği", padx=8, pady=4
        )
        grafik_kart.pack(side="right", fill="both", expand=True, padx=(5, 0))

        self.grafik_ciz(0, 0)

    def grafik_ciz(self, dolu_sayisi, bos_sayisi):
        """Matplotlib kullanarak Tkinter içine pasta (pie) grafiği çizer"""
        for widget in self.grafik_frame.winfo_children():
            widget.destroy()

        fig = Figure(figsize=(3.3, 2.2), dpi=88)
        fig.patch.set_facecolor(TEMA["card"])
        ax = fig.add_subplot(111)
        ax.set_facecolor(TEMA["card"])

        if dolu_sayisi == 0 and bos_sayisi == 0:
            etiketler = ["Kayıt Yok"]
            degerler = [1]
            renkler = ["#E2E8F0"]
        else:
            etiketler = [f"Dolu ({dolu_sayisi})", f"Boş ({bos_sayisi})"]
            degerler = [dolu_sayisi, bos_sayisi]
            renkler = [TEMA["danger"], TEMA["secondary"]]

        ax.pie(
            degerler,
            labels=etiketler,
            colors=renkler,
            autopct="%1.1f%%",
            startangle=140,
            textprops={"fontsize": 8, "color": TEMA["text"]},
        )
        ax.set_title("Seçilen Tarihteki Oda Durumu", fontsize=9, fontweight="bold", color=TEMA["text"])
        fig.tight_layout(pad=0.6)

        canvas = FigureCanvasTkAgg(fig, master=self.grafik_frame)
        canvas.draw()
        canvas.get_tk_widget().configure(bg=TEMA["card"])
        canvas.get_tk_widget().pack(fill="both", expand=True)

    def tarih_bazli_durum_sorgula(self):
        tarih_str = self.ent_sorgu_tarih.get().strip()
        if not tarih_str:
            messagebox.showwarning("Uyarı", "Lütfen sorgulamak için bir tarih girin!")
            return

        try:
            secilen_tarih_dt = tarih_dönüştür(tarih_str)
        except ValueError:
            messagebox.showerror("Geçersiz Tarih", HataMesajlari.GECERSIZ_TARIH_FORMATI)
            return

        rooms = FileManager.load_rooms()
        reservations = FileManager.load_reservations()

        toplam_oda_sayisi = len(rooms)
        if toplam_oda_sayisi == 0:
            messagebox.showwarning("Uyarı", "Sistemde kayıtlı oda bulunmuyor!")
            return

        dolu_oda_nolar = set()
        dolu_oda_detay = {}

        for rez in reservations:
            if rez.get("status", "Aktif") == "Aktif":
                try:
                    rez_giris = tarih_dönüştür(rez["giris_tarihi"])
                    rez_cikis = tarih_dönüştür(rez["cikis_tarihi"])

                    if rez_giris <= secilen_tarih_dt < rez_cikis:
                        dolu_oda_nolar.add(rez["room_no"])
                        dolu_oda_detay[rez["room_no"]] = {
                            "musteri": rez["ad_soyad"],
                            "cikis": rez["cikis_tarihi"],
                        }
                except ValueError:
                    continue

        dolu_oda_sayisi = len(dolu_oda_nolar)
        bos_oda_sayisi = toplam_oda_sayisi - dolu_oda_sayisi
        doluluk_orani = (dolu_oda_sayisi / toplam_oda_sayisi) * 100

        self.lbl_doluluk_orani.config(text=f"Doluluk Oranı: %{doluluk_orani:.1f}")

        for item in self.tree_dolu.get_children():
            self.tree_dolu.delete(item)
        for item in self.tree_bos.get_children():
            self.tree_bos.delete(item)

        for oda in rooms:
            r_no = oda["room_no"]
            if r_no in dolu_oda_nolar:
                detay = dolu_oda_detay[r_no]
                self.tree_dolu.insert("", "end", values=(r_no, oda["type"], detay["musteri"], detay["cikis"]))
            else:
                self.tree_bos.insert("", "end", values=(r_no, oda["type"], oda["capacity"], int(oda["price"])))

        self.grafik_ciz(dolu_oda_sayisi, bos_oda_sayisi)