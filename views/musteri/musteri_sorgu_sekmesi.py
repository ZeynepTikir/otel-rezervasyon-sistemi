import tkinter as tk
from tkinter import messagebox

from core.database import FileManager
from core.messages import HataMesajlari
from views.theme import TEMA, buton_olustur, girdi_olustur, kart_olustur


class MusteriSorgulamaMixin:
    """Müşteri panelinin Rezervasyon Sorgula & İptal sekmesine ait fonksiyonlar ve arayüz"""

    def sorgulama_arayuzu_kur(self):
        # --- SORGULAMA GİRİŞ KARTI ---
        sorgu_kart, sorgu_ic = kart_olustur(self.sekme_sorgula, baslik="Rezervasyon Sorgula", padx=14, pady=8)
        sorgu_kart.pack(fill="x", padx=14, pady=(8, 6))

        giris_kutu = tk.Frame(sorgu_ic, bg=TEMA["card"])
        giris_kutu.pack(fill="x")

        tk.Label(giris_kutu, text="Rezervasyon No:", bg=TEMA["card"], fg=TEMA["text"], font=TEMA["font_bold"]).grid(
            row=0, column=0, padx=(0, 8), pady=2, sticky="w"
        )
        self.entry_sorgu_no = girdi_olustur(giris_kutu, width=22)
        self.entry_sorgu_no.grid(row=0, column=1, padx=(0, 12), pady=2)

        btn_sorgula = buton_olustur(
            giris_kutu,
            metin="Sorgula",
            komut=self.rezervasyon_sorgula,
            bg_renk=TEMA["primary"],
            hover_renk=TEMA["primary_hover"],
            padx=16,
            pady=6,
        )
        btn_sorgula.grid(row=0, column=2, pady=2)

        # --- DETAY KARTI ---
        detay_kart, self.detay_frame = kart_olustur(
            self.sekme_sorgula, baslik="Rezervasyon Detayları", padx=16, pady=8
        )
        detay_kart.pack(fill="both", expand=True, padx=14, pady=(0, 6))

        self._varsayilan_detay_mesaji_goster()

        # --- İPTAL BUTONU ALANI ---
        iptal_bar = tk.Frame(self.sekme_sorgula, bg=TEMA["bg"])
        iptal_bar.pack(fill="x", padx=14, pady=(0, 8))

        self.btn_iptal_et = buton_olustur(
            iptal_bar,
            metin="Bu Rezervasyonu İptal Et",
            komut=self.rezervasyon_iptal_et,
            bg_renk=TEMA["danger"],
            hover_renk=TEMA["danger_hover"],
            padx=16,
            pady=7,
        )
        self.btn_iptal_et.config(state="disabled")
        self.btn_iptal_et.pack(side="right")

        self.aktif_sorgulanan_rez_no = None

    def _varsayilan_detay_mesaji_goster(self):
        for widget in self.detay_frame.winfo_children():
            widget.destroy()

        self.lbl_sorgu_bilgi = tk.Label(
            self.detay_frame,
            text="Lütfen sorgulamak istediğiniz rezervasyon numarasını girin.",
            font=TEMA["font_body"],
            fg=TEMA["muted"],
            bg=TEMA["card"],
        )
        self.lbl_sorgu_bilgi.pack(pady=24)

    def rezervasyon_sorgula(self):
        """Rezervasyon numarasına göre detayları kart üzerinde gösterir"""
        aranan_no = self.entry_sorgu_no.get().strip().upper()
        if not aranan_no:
            messagebox.showwarning("Uyarı", HataMesajlari.REZ_SECILMEDI)
            return

        all_reservations = FileManager.load_reservations()
        hedef_rez = next((r for r in all_reservations if r["rez_no"] == aranan_no), None)

        for widget in self.detay_frame.winfo_children():
            widget.destroy()

        if not hedef_rez:
            lbl_hata = tk.Label(
                self.detay_frame,
                text="Girilen rezervasyon numarasına ait kayıt bulunamadı!",
                font=TEMA["font_bold"],
                fg=TEMA["danger"],
                bg=TEMA["card"],
            )
            lbl_hata.pack(pady=20)
            self.btn_iptal_et.config(state="disabled")
            self.aktif_sorgulanan_rez_no = None
            return

        self.aktif_sorgulanan_rez_no = hedef_rez["rez_no"]
        durum_metni = hedef_rez.get("status", "Aktif")
        durum_renk = TEMA["success"] if durum_metni == "Aktif" else TEMA["danger"]

        detaylar = [
            ("Rezervasyon Numarası:", hedef_rez["rez_no"]),
            ("Müşteri Ad Soyad:", hedef_rez["ad_soyad"]),
            ("Telefon Numarası:", hedef_rez["telefon"]),
            ("Oda Numarası:", hedef_rez["room_no"]),
            ("Kişi Sayısı:", hedef_rez.get("kisi_sayisi", "-")),
            ("Giriş Tarihi:", hedef_rez["giris_tarihi"]),
            ("Çıkış Tarihi:", hedef_rez["cikis_tarihi"]),
            ("Toplam Gece Sayısı:", f"{hedef_rez.get('gece_sayisi', '-')} Gece"),
            ("Toplam Ücret:", f"{int(hedef_rez['toplam_ucret'])} TL"),
            ("Rezervasyon Durumu:", durum_metni),
        ]

        tablo_ic = tk.Frame(self.detay_frame, bg=TEMA["card"])
        tablo_ic.pack(anchor="nw", fill="x")

        for idx, (etiket, deger) in enumerate(detaylar):
            tk.Label(
                tablo_ic,
                text=etiket,
                font=TEMA["font_bold"],
                fg=TEMA["text"],
                bg=TEMA["card"],
                anchor="w",
            ).grid(row=idx, column=0, sticky="w", pady=2)

            lbl_val = tk.Label(
                tablo_ic,
                text=str(deger),
                font=TEMA["font_bold"] if etiket == "Rezervasyon Durumu:" else TEMA["font_body"],
                fg=durum_renk if etiket == "Rezervasyon Durumu:" else TEMA["text"],
                bg=TEMA["card"],
                anchor="w",
            )
            lbl_val.grid(row=idx, column=1, sticky="w", padx=(16, 0), pady=2)

        if durum_metni == "Aktif":
            self.btn_iptal_et.config(state="normal")
        else:
            self.btn_iptal_et.config(state="disabled")

    def rezervasyon_iptal_et(self):
        """Müşterinin sorguladığı aktif rezervasyonu iptal eder"""
        if not self.aktif_sorgulanan_rez_no:
            return

        onay = messagebox.askyesno(
            "İptal Onayı",
            f"{self.aktif_sorgulanan_rez_no} numaralı rezervasyonunuzu iptal etmek istediğinize emin misiniz?",
        )
        if onay:
            reservations = FileManager.load_reservations()
            for rez in reservations:
                if rez["rez_no"] == self.aktif_sorgulanan_rez_no:
                    rez["status"] = "İptal Edildi"
                    break
            FileManager.save_reservations(reservations)
            messagebox.showinfo("Başarılı", "Rezervasyonunuz başarıyla iptal edildi.")
            self.rezervasyon_sorgula()