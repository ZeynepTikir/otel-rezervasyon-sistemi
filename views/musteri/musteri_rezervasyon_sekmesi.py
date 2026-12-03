import tkinter as tk
from tkinter import messagebox, ttk

from core.database import FileManager
from core.helpers import benzersiz_rezervasyon_no, tarih_çakışıyor_mu, tarih_dönüştür
from core.messages import HataMesajlari
from views.theme import TEMA, buton_olustur, girdi_olustur, kart_olustur


class MusteriRezervasyonMixin:
    """Müşteri panelinin Oda Arama & Rezervasyon sekmesine ait fonksiyonlar ve arayüz"""

    def rezervasyon_yap_arayuzu_kur(self):
        # --- ARAMA KARTI ---
        arama_kart, arama_ic = kart_olustur(self.sekme_rez_yap, baslik="Arama & Filtreleme", padx=14, pady=8)
        arama_kart.pack(fill="x", padx=14, pady=(8, 5))

        alan_kutu = tk.Frame(arama_ic, bg=TEMA["card"])
        alan_kutu.pack(fill="x")

        tk.Label(alan_kutu, text="Giriş (GG.AA.YYYY):", bg=TEMA["card"], fg=TEMA["text"], font=TEMA["font_bold"]).grid(
            row=0, column=0, padx=(0, 5), pady=2, sticky="w"
        )
        self.entry_giris = girdi_olustur(alan_kutu, width=12)
        self.entry_giris.grid(row=0, column=1, padx=(0, 10), pady=2)

        tk.Label(alan_kutu, text="Çıkış (GG.AA.YYYY):", bg=TEMA["card"], fg=TEMA["text"], font=TEMA["font_bold"]).grid(
            row=0, column=2, padx=(0, 5), pady=2, sticky="w"
        )
        self.entry_cikis = girdi_olustur(alan_kutu, width=12)
        self.entry_cikis.grid(row=0, column=3, padx=(0, 10), pady=2)

        tk.Label(alan_kutu, text="Kişi Sayısı:", bg=TEMA["card"], fg=TEMA["text"], font=TEMA["font_bold"]).grid(
            row=0, column=4, padx=(0, 5), pady=2, sticky="w"
        )
        self.entry_kisi = girdi_olustur(alan_kutu, width=5)
        self.entry_kisi.insert(0, "1")
        self.entry_kisi.grid(row=0, column=5, padx=(0, 10), pady=2)

        btn_ara = buton_olustur(
            alan_kutu,
            metin="Uygun Oda Ara",
            komut=self.uygun_odalari_ara,
            bg_renk=TEMA["primary"],
            hover_renk=TEMA["primary_hover"],
            padx=14,
            pady=6,
        )
        btn_ara.grid(row=0, column=6, padx=(4, 0), pady=2)

        # --- TABLO KARTI (TREEVIEW) ---
        tablo_kart, tablo_ic = kart_olustur(self.sekme_rez_yap, baslik="Uygun Odalar", padx=14, pady=8)
        tablo_kart.pack(fill="x", padx=14, pady=5)

        columns = ("room_no", "type", "capacity", "price")
        self.tree = ttk.Treeview(
            tablo_ic,
            columns=columns,
            show="headings",
            height=4,
            style="Modern.Treeview",
        )

        self.tree.heading("room_no", text="Oda Numarası")
        self.tree.heading("type", text="Oda Tipi")
        self.tree.heading("capacity", text="Kişi Kapasitesi")
        self.tree.heading("price", text="Gecelik Fiyat (TL)")

        self.tree.column("room_no", width=120, anchor="center")
        self.tree.column("type", width=180, anchor="center")
        self.tree.column("capacity", width=130, anchor="center")
        self.tree.column("price", width=140, anchor="center")

        scrollbar = ttk.Scrollbar(tablo_ic, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="x", expand=True)
        scrollbar.pack(side="right", fill="y")

        # --- REZERVASYON BİLGİSİ KARTI ---
        rez_kart, rez_ic = kart_olustur(self.sekme_rez_yap, baslik="Müşteri Bilgileri ve Rezervasyon", padx=14, pady=8)
        rez_kart.pack(fill="x", padx=14, pady=(5, 8))

        form_kutu = tk.Frame(rez_ic, bg=TEMA["card"])
        form_kutu.pack(fill="x")

        tk.Label(form_kutu, text="Ad Soyad:", bg=TEMA["card"], fg=TEMA["text"], font=TEMA["font_bold"]).grid(
            row=0, column=0, padx=(0, 5), pady=2, sticky="w"
        )
        self.entry_ad = girdi_olustur(form_kutu, width=18)
        self.entry_ad.grid(row=0, column=1, padx=(0, 12), pady=2)

        tk.Label(form_kutu, text="Telefon:", bg=TEMA["card"], fg=TEMA["text"], font=TEMA["font_bold"]).grid(
            row=0, column=2, padx=(0, 5), pady=2, sticky="w"
        )
        self.entry_tel = girdi_olustur(form_kutu, width=15)
        self.entry_tel.grid(row=0, column=3, padx=(0, 12), pady=2)

        btn_rezerve = buton_olustur(
            form_kutu,
            metin="Rezervasyonu Tamamla",
            komut=self.rezervasyon_yap,
            bg_renk=TEMA["secondary"],
            hover_renk=TEMA["secondary_hover"],
            padx=16,
            pady=7,
        )
        btn_rezerve.grid(row=0, column=4, padx=(4, 0), pady=2)

    def uygun_odalari_ara(self):
        """Tarih çakışması ve kapasite kontrolü yaparak uygun odaları listeler."""
        for item in self.tree.get_children():
            self.tree.delete(item)

        giris_str = self.entry_giris.get().strip()
        cikis_str = self.entry_cikis.get().strip()
        kisi_str = self.entry_kisi.get().strip()

        if not giris_str or not cikis_str or not kisi_str:
            messagebox.showerror("Eksik Bilgi", HataMesajlari.BOS_ALAN)
            return

        try:
            giris_dt = tarih_dönüştür(giris_str)
            cikis_dt = tarih_dönüştür(cikis_str)
        except ValueError:
            messagebox.showerror("Geçersiz Tarih", HataMesajlari.GECERSIZ_TARIH_FORMATI)
            return

        try:
            kisi_sayisi = int(kisi_str)
            if kisi_sayisi <= 0:
                messagebox.showerror("Hatalı Değer", "Kişi sayısı en az 1 olmalıdır!")
                return
        except ValueError:
            messagebox.showerror("Hatalı Veri Girişi", HataMesajlari.SAYISAL_KAPASITE)
            return

        if cikis_dt <= giris_dt:
            messagebox.showerror("Hata", HataMesajlari.CIKIS_GIRIS_KONTROL)
            return

        all_rooms = FileManager.load_rooms()
        all_reservations = FileManager.load_reservations()

        uygun_odalar = []

        for room in all_rooms:
            if room["capacity"] < kisi_sayisi:
                continue

            cakisma_var = False
            for rez in all_reservations:
                if rez.get("status") == "İptal Edildi":
                    continue

                if rez["room_no"] == room["room_no"]:
                    try:
                        rez_giris = tarih_dönüştür(rez["giris_tarihi"])
                        rez_cikis = tarih_dönüştür(rez["cikis_tarihi"])

                        if tarih_çakışıyor_mu(giris_dt, cikis_dt, rez_giris, rez_cikis):
                            cakisma_var = True
                            break
                    except ValueError:
                        continue

            if not cakisma_var:
                uygun_odalar.append(room)

        if not uygun_odalar:
            messagebox.showinfo("Bilgi", "Seçilen tarihlerde ve kişi sayısında uygun oda bulunamadı.")
        else:
            for oda in uygun_odalar:
                self.tree.insert("", "end", values=(oda["room_no"], oda["type"], oda["capacity"], int(oda["price"])))

    def rezervasyon_yap(self):
        """Seçilen odaya rezervasyon oluşturur ve tutarı otomatik hesaplar."""
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Uyarı", HataMesajlari.ODA_SECILMEDI)
            return

        ad_soyad = self.entry_ad.get().strip()
        telefon = self.entry_tel.get().strip()

        if not ad_soyad or not telefon:
            messagebox.showwarning("Uyarı", HataMesajlari.BOS_ALAN)
            return

        item_values = self.tree.item(selected_item)["values"]
        room_no = item_values[0]
        gecelik_fiyat = int(float(item_values[3]))

        giris_str = self.entry_giris.get().strip()
        cikis_str = self.entry_cikis.get().strip()

        try:
            kisi_sayisi = int(self.entry_kisi.get().strip())
        except ValueError:
            messagebox.showerror("Hatalı Veri Girişi", HataMesajlari.SAYISAL_KAPASITE)
            return

        try:
            giris_dt = tarih_dönüştür(giris_str)
            cikis_dt = tarih_dönüştür(cikis_str)
        except ValueError:
            messagebox.showerror("Geçersiz Tarih", HataMesajlari.GECERSIZ_TARIH_FORMATI)
            return

        gece_sayisi = (cikis_dt - giris_dt).days
        toplam_fiyat = gece_sayisi * gecelik_fiyat

        onay = messagebox.askyesno(
            "Rezervasyon Onayı",
            f"Oda No: {room_no}\n"
            f"Konaklama Süresi: {gece_sayisi} Gece\n"
            f"Gecelik Fiyat: {gecelik_fiyat} TL\n"
            f"Toplam Ücret: {toplam_fiyat} TL\n\n"
            f"Rezervasyonu onaylıyor musunuz?",
        )

        if onay:
            rez_no = benzersiz_rezervasyon_no()
            yeni_rezervasyon = {
                "rez_no": rez_no,
                "ad_soyad": ad_soyad,
                "telefon": telefon,
                "room_no": room_no,
                "giris_tarihi": giris_str,
                "cikis_tarihi": cikis_str,
                "kisi_sayisi": kisi_sayisi,
                "gece_sayisi": gece_sayisi,
                "toplam_ucret": toplam_fiyat,
                "status": "Aktif",
            }

            reservations = FileManager.load_reservations()
            reservations.append(yeni_rezervasyon)
            FileManager.save_reservations(reservations)

            messagebox.showinfo("Başarılı", f"Rezervasyonunuz Oluşturuldu!\nRezervasyon No: {rez_no}")
            self.uygun_odalari_ara()