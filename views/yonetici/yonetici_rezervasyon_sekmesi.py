import tkinter as tk
from tkinter import messagebox, ttk

from core.database import FileManager
from core.helpers import tarih_çakışıyor_mu, tarih_dönüştür
from core.messages import HataMesajlari
from views.theme import TEMA, buton_olustur, girdi_olustur, kart_olustur


class RezervasyonYonetimiMixin:
    """Yönetici panelinin Rezervasyonlar sekmesine ait fonksiyonlar ve arayüz"""

    def rezervasyon_yonetimi_arayuzu_kur(self):
        arama_kart, arama_ic = kart_olustur(self.sekme_rez, baslik="Rezervasyon Arama", padx=14, pady=8)
        arama_kart.pack(fill="x", padx=14, pady=(8, 5))

        search_frame = tk.Frame(arama_ic, bg=TEMA["card"])
        search_frame.pack(fill="x")

        tk.Label(
            search_frame,
            text="Rezervasyon Ara:",
            bg=TEMA["card"],
            fg=TEMA["text"],
            font=TEMA["font_bold"],
        ).pack(side="left", padx=(0, 8))

        self.ent_rez_arama = girdi_olustur(search_frame, width=26)
        self.ent_rez_arama.pack(side="left", padx=(0, 8))
        self.ent_rez_arama.bind("<KeyRelease>", self.rezervasyonlari_ara)

        btn_temizle = buton_olustur(
            search_frame,
            metin="Sıfırla",
            komut=self.rezervasyonlari_yukle,
            bg_renk="#E2E8F0",
            hover_renk="#CBD5E1",
            fg_renk=TEMA["text"],
            padx=12,
            pady=5,
        )
        btn_temizle.pack(side="left")

        tablo_kart, tablo_ic = kart_olustur(self.sekme_rez, baslik="Rezervasyon Listesi", padx=14, pady=8)
        tablo_kart.pack(fill="both", expand=True, padx=14, pady=5)

        columns = ("rez_no", "ad_soyad", "room_no", "giris", "cikis", "kisi", "ucret", "status")
        self.tree_rez = ttk.Treeview(
            tablo_ic,
            columns=columns,
            show="headings",
            height=7,
            style="Modern.Treeview",
        )

        self.tree_rez.heading("rez_no", text="Rez. No")
        self.tree_rez.heading("ad_soyad", text="Müşteri Ad Soyad")
        self.tree_rez.heading("room_no", text="Oda No")
        self.tree_rez.heading("giris", text="Giriş Tarihi")
        self.tree_rez.heading("cikis", text="Çıkış Tarihi")
        self.tree_rez.heading("kisi", text="Kişi")
        self.tree_rez.heading("ucret", text="Toplam (TL)")
        self.tree_rez.heading("status", text="Durum")

        self.tree_rez.column("rez_no", width=85, anchor="center")
        self.tree_rez.column("ad_soyad", width=140, anchor="w")
        self.tree_rez.column("room_no", width=65, anchor="center")
        self.tree_rez.column("giris", width=90, anchor="center")
        self.tree_rez.column("cikis", width=90, anchor="center")
        self.tree_rez.column("kisi", width=55, anchor="center")
        self.tree_rez.column("ucret", width=85, anchor="center")
        self.tree_rez.column("status", width=85, anchor="center")

        scrollbar = ttk.Scrollbar(tablo_ic, orient="vertical", command=self.tree_rez.yview)
        self.tree_rez.configure(yscrollcommand=scrollbar.set)
        self.tree_rez.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        rez_btn_frame = tk.Frame(self.sekme_rez, bg=TEMA["bg"])
        rez_btn_frame.pack(fill="x", padx=14, pady=(2, 8))

        btn_detay = buton_olustur(
            rez_btn_frame,
            metin="Rezervasyon Detayları",
            komut=self.rezervasyon_detay_penceresi_ac,
            bg_renk=TEMA["primary"],
            hover_renk=TEMA["primary_hover"],
            padx=14,
            pady=7,
        )
        btn_detay.pack(side="left", padx=(0, 8))

        btn_rez_guncelle = buton_olustur(
            rez_btn_frame,
            metin="Rezervasyonu Güncelle",
            komut=self.rezervasyon_guncelle_penceresi_ac,
            bg_renk="#D97706",
            hover_renk="#B45309",
            padx=14,
            pady=7,
        )
        btn_rez_guncelle.pack(side="left", padx=(0, 8))

        btn_rez_iptal = buton_olustur(
            rez_btn_frame,
            metin="Rezervasyonu İptal Et",
            komut=self.rezervasyon_iptal_et,
            bg_renk=TEMA["danger"],
            hover_renk=TEMA["danger_hover"],
            padx=14,
            pady=7,
        )
        btn_rez_iptal.pack(side="left")

    def rezervasyonlari_yukle(self):
        self.ent_rez_arama.delete(0, tk.END)
        for item in self.tree_rez.get_children():
            self.tree_rez.delete(item)
        reservations = FileManager.load_reservations()
        for rez in reservations:
            self.tree_rez.insert(
                "",
                "end",
                values=(
                    rez["rez_no"],
                    rez["ad_soyad"],
                    rez["room_no"],
                    rez["giris_tarihi"],
                    rez["cikis_tarihi"],
                    rez.get("kisi_sayisi", 1),
                    int(rez["toplam_ucret"]),
                    rez.get("status", "Aktif"),
                ),
            )

    def rezervasyonlari_ara(self, event=None):
        arama = self.ent_rez_arama.get().strip().lower()
        for item in self.tree_rez.get_children():
            self.tree_rez.delete(item)
        reservations = FileManager.load_reservations()
        for rez in reservations:
            if (
                arama in str(rez["rez_no"]).lower()
                or arama in str(rez["ad_soyad"]).lower()
                or arama in str(rez["telefon"]).lower()
                or arama in str(rez["room_no"]).lower()
            ):
                self.tree_rez.insert(
                    "",
                    "end",
                    values=(
                        rez["rez_no"],
                        rez["ad_soyad"],
                        rez["room_no"],
                        rez["giris_tarihi"],
                        rez["cikis_tarihi"],
                        rez.get("kisi_sayisi", 1),
                        int(rez["toplam_ucret"]),
                        rez.get("status", "Aktif"),
                    ),
                )

    def rezervasyon_detay_penceresi_ac(self):
        selected_item = self.tree_rez.selection()
        if not selected_item:
            messagebox.showwarning("Uyarı", HataMesajlari.REZ_SECILMEDI)
            return

        item_values = self.tree_rez.item(selected_item)["values"]
        rez_no = item_values[0]

        reservations = FileManager.load_reservations()
        hedef_rez = next((r for r in reservations if r["rez_no"] == rez_no), None)

        if not hedef_rez:
            messagebox.showerror("Hata", HataMesajlari.REZ_BULUNAMADI)
            return

        top = tk.Toplevel(self)
        top.title(f"Rezervasyon Detayı - {rez_no}")
        top.geometry("420x440")
        top.resizable(False, False)
        top.configure(bg=TEMA["bg"])

        kart, ic = kart_olustur(top, baslik="Rezervasyon ve Müşteri Detayları", padx=18, pady=14)
        kart.pack(fill="both", expand=True, padx=14, pady=14)

        detaylar = [
            ("Rezervasyon Numarası:", hedef_rez["rez_no"]),
            ("Müşteri Ad Soyad:", hedef_rez["ad_soyad"]),
            ("Telefon Numarası:", hedef_rez["telefon"]),
            ("Oda Numarası:", hedef_rez["room_no"]),
            ("Kişi Sayısı:", hedef_rez.get("kisi_sayisi", "-")),
            ("Giriş Tarihi:", hedef_rez["giris_tarihi"]),
            ("Çıkış Tarihi:", hedef_rez["cikis_tarihi"]),
            ("Konaklama Süresi:", f"{hedef_rez.get('gece_sayisi', '-')} Gece"),
            ("Toplam Ücret:", f"{int(hedef_rez['toplam_ucret'])} TL"),
            ("Rezervasyon Durumu:", hedef_rez.get("status", "Aktif")),
        ]

        tablo_ic = tk.Frame(ic, bg=TEMA["card"])
        tablo_ic.pack(fill="x", anchor="nw")

        for idx, (etiket, deger) in enumerate(detaylar):
            tk.Label(
                tablo_ic,
                text=etiket,
                font=TEMA["font_bold"],
                fg=TEMA["text"],
                bg=TEMA["card"],
                anchor="w",
            ).grid(row=idx, column=0, sticky="w", pady=3)
            tk.Label(
                tablo_ic,
                text=str(deger),
                font=TEMA["font_body"],
                fg=TEMA["text"],
                bg=TEMA["card"],
                anchor="w",
            ).grid(row=idx, column=1, sticky="w", padx=(12, 0), pady=3)

        buton_olustur(
            ic,
            metin="Kapat",
            komut=top.destroy,
            bg_renk="#64748B",
            hover_renk="#475569",
            padx=16,
            pady=7,
            width=14,
        ).pack(pady=(16, 0))

    def rezervasyon_guncelle_penceresi_ac(self):
        selected_item = self.tree_rez.selection()
        if not selected_item:
            messagebox.showwarning("Uyarı", HataMesajlari.REZ_SECILMEDI)
            return

        item_values = self.tree_rez.item(selected_item)["values"]
        rez_no = item_values[0]

        reservations = FileManager.load_reservations()
        hedef_rez = next((r for r in reservations if r["rez_no"] == rez_no), None)

        if not hedef_rez or hedef_rez.get("status") == "İptal Edildi":
            messagebox.showerror("Hata", HataMesajlari.REZ_BULUNAMADI)
            return

        top = tk.Toplevel(self)
        top.title(f"Rezervasyon Düzenle - {rez_no}")
        top.geometry("360x290")
        top.resizable(False, False)
        top.configure(bg=TEMA["bg"])

        kart, ic = kart_olustur(top, baslik=f"Müşteri: {hedef_rez['ad_soyad']}", padx=18, pady=14)
        kart.pack(fill="both", expand=True, padx=14, pady=14)

        form = tk.Frame(ic, bg=TEMA["card"])
        form.pack(pady=4)

        tk.Label(form, text="Oda No:", bg=TEMA["card"], fg=TEMA["text"], font=TEMA["font_bold"]).grid(
            row=0, column=0, pady=6, padx=(0, 8), sticky="e"
        )
        ent_oda = girdi_olustur(form, width=14)
        ent_oda.insert(0, str(hedef_rez["room_no"]))
        ent_oda.grid(row=0, column=1, pady=6)

        tk.Label(form, text="Giriş (GG.AA.YYYY):", bg=TEMA["card"], fg=TEMA["text"], font=TEMA["font_bold"]).grid(
            row=1, column=0, pady=6, padx=(0, 8), sticky="e"
        )
        ent_giris = girdi_olustur(form, width=14)
        ent_giris.insert(0, hedef_rez["giris_tarihi"])
        ent_giris.grid(row=1, column=1, pady=6)

        tk.Label(form, text="Çıkış (GG.AA.YYYY):", bg=TEMA["card"], fg=TEMA["text"], font=TEMA["font_bold"]).grid(
            row=2, column=0, pady=6, padx=(0, 8), sticky="e"
        )
        ent_cikis = girdi_olustur(form, width=14)
        ent_cikis.insert(0, hedef_rez["cikis_tarihi"])
        ent_cikis.grid(row=2, column=1, pady=6)

        def kaydet_degisiklik():
            try:
                yeni_oda_no = int(ent_oda.get().strip())
            except ValueError:
                messagebox.showerror("Hatalı Veri", HataMesajlari.SAYISAL_ODA_NO)
                return

            yeni_giris_str = ent_giris.get().strip()
            yeni_cikis_str = ent_cikis.get().strip()

            try:
                yeni_giris_dt = tarih_dönüştür(yeni_giris_str)
                yeni_cikis_dt = tarih_dönüştür(yeni_cikis_str)
            except ValueError:
                messagebox.showerror("Geçersiz Tarih", HataMesajlari.GECERSIZ_TARIH_FORMATI)
                return

            if yeni_cikis_dt <= yeni_giris_dt:
                messagebox.showerror("Hata", HataMesajlari.CIKIS_GIRIS_KONTROL)
                return

            rooms = FileManager.load_rooms()
            secilen_oda = next((r for r in rooms if r["room_no"] == yeni_oda_no), None)

            if not secilen_oda:
                messagebox.showerror("Hata", HataMesajlari.ODA_BULUNAMADI)
                return

            if hedef_rez["kisi_sayisi"] > secilen_oda["capacity"]:
                messagebox.showerror("Hata", f"{HataMesajlari.KISI_KAPASITE_ASIMI} ({secilen_oda['capacity']})")
                return

            for rez in reservations:
                if rez["rez_no"] != rez_no and rez.get("status", "Aktif") == "Aktif":
                    if rez["room_no"] == yeni_oda_no:
                        r_giris = tarih_dönüştür(rez["giris_tarihi"])
                        r_cikis = tarih_dönüştür(rez["cikis_tarihi"])
                        if tarih_çakışıyor_mu(yeni_giris_dt, yeni_cikis_dt, r_giris, r_cikis):
                            messagebox.showerror("Hata", HataMesajlari.TARIH_CAKISMA)
                            return

            gece_sayisi = (yeni_cikis_dt - yeni_giris_dt).days
            yeni_toplam_ucret = gece_sayisi * secilen_oda["price"]

            hedef_rez["room_no"] = yeni_oda_no
            hedef_rez["giris_tarihi"] = yeni_giris_str
            hedef_rez["cikis_tarihi"] = yeni_cikis_str
            hedef_rez["gece_sayisi"] = gece_sayisi
            hedef_rez["toplam_ucret"] = yeni_toplam_ucret

            FileManager.save_reservations(reservations)
            messagebox.showinfo("Başarılı", "Rezervasyon başarıyla güncellendi!")
            top.destroy()
            self.rezervasyonlari_yukle()
            self.musterileri_yukle()
            self.istatistikleri_guncelle()

        buton_olustur(
            ic,
            metin="Güncellemeyi Onayla",
            komut=kaydet_degisiklik,
            bg_renk=TEMA["primary"],
            hover_renk=TEMA["primary_hover"],
            padx=16,
            pady=8,
        ).pack(pady=(12, 0))

    def rezervasyon_iptal_et(self):
        selected_item = self.tree_rez.selection()
        if not selected_item:
            messagebox.showwarning("Uyarı", HataMesajlari.REZ_SECILMEDI)
            return

        item_values = self.tree_rez.item(selected_item)["values"]
        rez_no = item_values[0]
        durum = item_values[7]

        if durum == "İptal Edildi":
            messagebox.showinfo("Bilgi", "Bu rezervasyon zaten iptal edilmiş.")
            return

        onay = messagebox.askyesno("Onay", f"{rez_no} numaralı rezervasyonu iptal etmek istediğinize emin misiniz?")
        if onay:
            reservations = FileManager.load_reservations()
            for rez in reservations:
                if rez["rez_no"] == rez_no:
                    rez["status"] = "İptal Edildi"
                    break
            FileManager.save_reservations(reservations)
            messagebox.showinfo("Başarılı", "Rezervasyon başarıyla iptal edildi.")
            self.rezervasyonlari_yukle()
            self.musterileri_yukle()
            self.istatistikleri_guncelle()