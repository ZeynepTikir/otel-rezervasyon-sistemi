import tkinter as tk
from tkinter import messagebox, ttk

from core.database import FileManager
from core.messages import HataMesajlari
from views.theme import TEMA, buton_olustur, girdi_olustur, kart_olustur


class OdaYonetimiMixin:
    """Yönetici panelinin Oda Yönetimi sekmesine ait fonksiyonlar ve arayüz"""

    def oda_yonetimi_arayuzu_kur(self):
        tablo_kart, tablo_ic = kart_olustur(self.sekme_oda, baslik="Sistemdeki Odalar", padx=14, pady=8)
        tablo_kart.pack(fill="x", padx=14, pady=(8, 5))

        columns = ("room_no", "type", "capacity", "price")
        self.tree_odalari = ttk.Treeview(
            tablo_ic,
            columns=columns,
            show="headings",
            height=6,
            style="Modern.Treeview",
        )
        self.tree_odalari.heading("room_no", text="Oda Numarası")
        self.tree_odalari.heading("type", text="Oda Tipi")
        self.tree_odalari.heading("capacity", text="Kapasite")
        self.tree_odalari.heading("price", text="Fiyat (TL)")

        self.tree_odalari.column("room_no", width=120, anchor="center")
        self.tree_odalari.column("type", width=180, anchor="center")
        self.tree_odalari.column("capacity", width=120, anchor="center")
        self.tree_odalari.column("price", width=140, anchor="center")

        scrollbar = ttk.Scrollbar(tablo_ic, orient="vertical", command=self.tree_odalari.yview)
        self.tree_odalari.configure(yscrollcommand=scrollbar.set)
        self.tree_odalari.pack(side="left", fill="x", expand=True)
        scrollbar.pack(side="right", fill="y")

        btn_frame = tk.Frame(self.sekme_oda, bg=TEMA["bg"])
        btn_frame.pack(fill="x", padx=14, pady=4)

        btn_listele = buton_olustur(
            btn_frame,
            metin="Odaları Yenile",
            komut=self.odalari_yukle,
            bg_renk="#E2E8F0",
            hover_renk="#CBD5E1",
            fg_renk=TEMA["text"],
            padx=14,
            pady=6,
        )
        btn_listele.pack(side="left", padx=(0, 8))

        btn_oda_guncelle = buton_olustur(
            btn_frame,
            metin="Seçilen Odayı Güncelle",
            komut=self.oda_guncelle_penceresi_ac,
            bg_renk="#D97706",
            hover_renk="#B45309",
            padx=14,
            pady=6,
        )
        btn_oda_guncelle.pack(side="left", padx=(0, 8))

        btn_oda_sil = buton_olustur(
            btn_frame,
            metin="Seçilen Odayı Sil",
            komut=self.oda_sil,
            bg_renk=TEMA["danger"],
            hover_renk=TEMA["danger_hover"],
            padx=14,
            pady=6,
        )
        btn_oda_sil.pack(side="left")

        form_kart, form_ic = kart_olustur(self.sekme_oda, baslik="Yeni Oda Ekle", padx=14, pady=8)
        form_kart.pack(fill="x", padx=14, pady=(4, 8))

        form_frame = tk.Frame(form_ic, bg=TEMA["card"])
        form_frame.pack(fill="x")

        tk.Label(form_frame, text="Oda No:", bg=TEMA["card"], fg=TEMA["text"], font=TEMA["font_bold"]).grid(
            row=0, column=0, padx=(0, 4), pady=2, sticky="w"
        )
        self.ent_oda_no = girdi_olustur(form_frame, width=7)
        self.ent_oda_no.grid(row=0, column=1, padx=(0, 10), pady=2)

        tk.Label(form_frame, text="Oda Tipi:", bg=TEMA["card"], fg=TEMA["text"], font=TEMA["font_bold"]).grid(
            row=0, column=2, padx=(0, 4), pady=2, sticky="w"
        )
        self.combo_oda_tip = ttk.Combobox(form_frame, values=self.ODA_TIPLERI, width=14, state="readonly")
        self.combo_oda_tip.grid(row=0, column=3, padx=(0, 10), pady=2)
        self.combo_oda_tip.current(0)

        tk.Label(form_frame, text="Kapasite:", bg=TEMA["card"], fg=TEMA["text"], font=TEMA["font_bold"]).grid(
            row=0, column=4, padx=(0, 4), pady=2, sticky="w"
        )
        self.ent_oda_kap = girdi_olustur(form_frame, width=5)
        self.ent_oda_kap.grid(row=0, column=5, padx=(0, 10), pady=2)

        tk.Label(form_frame, text="Fiyat:", bg=TEMA["card"], fg=TEMA["text"], font=TEMA["font_bold"]).grid(
            row=0, column=6, padx=(0, 4), pady=2, sticky="w"
        )
        self.ent_oda_fiyat = girdi_olustur(form_frame, width=8)
        self.ent_oda_fiyat.grid(row=0, column=7, padx=(0, 10), pady=2)

        btn_ekle = buton_olustur(
            form_frame,
            metin="Oda Ekle",
            komut=self.yeni_oda_ekle,
            bg_renk=TEMA["secondary"],
            hover_renk=TEMA["secondary_hover"],
            padx=14,
            pady=6,
        )
        btn_ekle.grid(row=0, column=8, padx=(4, 0), pady=2)

    def odalari_yukle(self):
        for item in self.tree_odalari.get_children():
            self.tree_odalari.delete(item)
        rooms = FileManager.load_rooms()
        for oda in rooms:
            self.tree_odalari.insert(
                "", "end", values=(oda["room_no"], oda["type"], oda["capacity"], int(oda["price"]))
            )

    def yeni_oda_ekle(self):
        if (
            not self.ent_oda_no.get().strip()
            or not self.ent_oda_kap.get().strip()
            or not self.ent_oda_fiyat.get().strip()
        ):
            messagebox.showerror("Eksik Bilgi", HataMesajlari.BOS_ALAN)
            return

        try:
            room_no = int(self.ent_oda_no.get().strip())
        except ValueError:
            messagebox.showerror("Hatalı Veri Girişi", HataMesajlari.SAYISAL_ODA_NO)
            return

        try:
            kapasite = int(self.ent_oda_kap.get().strip())
            if kapasite <= 0:
                messagebox.showerror("Hatalı Değer", HataMesajlari.NEGATIF_DEGER)
                return
        except ValueError:
            messagebox.showerror("Hatalı Veri Girişi", HataMesajlari.SAYISAL_KAPASITE)
            return

        try:
            fiyat = int(float(self.ent_oda_fiyat.get().strip()))
            if fiyat <= 0:
                messagebox.showerror("Hatalı Değer", HataMesajlari.NEGATIF_DEGER)
                return
        except ValueError:
            messagebox.showerror("Hatalı Veri Girişi", HataMesajlari.SAYISAL_FIYAT)
            return

        oda_tipi = self.combo_oda_tip.get()

        rooms = FileManager.load_rooms()
        for r in rooms:
            if r["room_no"] == room_no:
                messagebox.showerror("Çakışma Hatası", HataMesajlari.ODA_NO_MEVCUT)
                return

        yeni_oda = {"room_no": room_no, "type": oda_tipi, "capacity": kapasite, "price": fiyat}
        rooms.append(yeni_oda)
        FileManager.save_rooms(rooms)

        messagebox.showinfo("Başarılı", "Yeni oda başarıyla eklendi.")
        self.ent_oda_no.delete(0, tk.END)
        self.ent_oda_kap.delete(0, tk.END)
        self.ent_oda_fiyat.delete(0, tk.END)
        self.odalari_yukle()

    def oda_guncelle_penceresi_ac(self):
        selected_item = self.tree_odalari.selection()
        if not selected_item:
            messagebox.showwarning("Uyarı", HataMesajlari.ODA_SECILMEDI)
            return

        item_values = self.tree_odalari.item(selected_item)["values"]
        room_no = int(item_values[0])
        mevcut_tip = item_values[1]
        mevcut_kapasite = item_values[2]
        mevcut_fiyat = item_values[3]

        top = tk.Toplevel(self)
        top.title(f"Oda Güncelle - Oda No: {room_no}")
        top.geometry("340x280")
        top.resizable(False, False)
        top.configure(bg=TEMA["bg"])

        kart, ic = kart_olustur(top, baslik=f"Oda Numarası: {room_no}", padx=18, pady=14)
        kart.pack(fill="both", expand=True, padx=14, pady=14)

        form = tk.Frame(ic, bg=TEMA["card"])
        form.pack(pady=4)

        tk.Label(form, text="Oda Tipi:", bg=TEMA["card"], fg=TEMA["text"], font=TEMA["font_bold"]).grid(
            row=0, column=0, pady=6, padx=(0, 8), sticky="e"
        )
        combo_tip = ttk.Combobox(form, values=self.ODA_TIPLERI, width=15, state="readonly")
        combo_tip.grid(row=0, column=1, pady=6)
        if mevcut_tip in self.ODA_TIPLERI:
            combo_tip.set(mevcut_tip)
        else:
            combo_tip.current(0)

        tk.Label(form, text="Yeni Kapasite:", bg=TEMA["card"], fg=TEMA["text"], font=TEMA["font_bold"]).grid(
            row=1, column=0, pady=6, padx=(0, 8), sticky="e"
        )
        ent_kap = girdi_olustur(form, width=13)
        ent_kap.insert(0, str(mevcut_kapasite))
        ent_kap.grid(row=1, column=1, pady=6)

        tk.Label(form, text="Yeni Fiyat (TL):", bg=TEMA["card"], fg=TEMA["text"], font=TEMA["font_bold"]).grid(
            row=2, column=0, pady=6, padx=(0, 8), sticky="e"
        )
        ent_fiyat = girdi_olustur(form, width=13)
        ent_fiyat.insert(0, str(mevcut_fiyat))
        ent_fiyat.grid(row=2, column=1, pady=6)

        def kaydet():
            try:
                yeni_kap = int(ent_kap.get().strip())
                if yeni_kap <= 0:
                    messagebox.showerror("Hatalı Değer", HataMesajlari.NEGATIF_DEGER)
                    return
            except ValueError:
                messagebox.showerror("Hatalı Veri Girişi", HataMesajlari.SAYISAL_KAPASITE)
                return

            try:
                yeni_fiyat = int(float(ent_fiyat.get().strip()))
                if yeni_fiyat <= 0:
                    messagebox.showerror("Hatalı Değer", HataMesajlari.NEGATIF_DEGER)
                    return
            except ValueError:
                messagebox.showerror("Hatalı Veri Girişi", HataMesajlari.SAYISAL_FIYAT)
                return

            yeni_tip = combo_tip.get()

            rooms = FileManager.load_rooms()
            for r in rooms:
                if r["room_no"] == room_no:
                    r["type"] = yeni_tip
                    r["capacity"] = yeni_kap
                    r["price"] = yeni_fiyat
                    break
            FileManager.save_rooms(rooms)
            messagebox.showinfo("Başarılı", "Oda bilgileri güncellendi!")
            top.destroy()
            self.odalari_yukle()

        buton_olustur(
            ic,
            metin="Değişiklikleri Kaydet",
            komut=kaydet,
            bg_renk=TEMA["secondary"],
            hover_renk=TEMA["secondary_hover"],
            padx=16,
            pady=8,
        ).pack(pady=(12, 0))

    def oda_sil(self):
        selected_item = self.tree_odalari.selection()
        if not selected_item:
            messagebox.showwarning("Uyarı", HataMesajlari.ODA_SECILMEDI)
            return

        item_values = self.tree_odalari.item(selected_item)["values"]
        room_no = int(item_values[0])

        reservations = FileManager.load_reservations()
        for rez in reservations:
            if rez["room_no"] == room_no and rez.get("status", "Aktif") == "Aktif":
                messagebox.showerror("Hata", HataMesajlari.ODA_SILINEMEZ_AKTIF_REZ)
                return

        onay = messagebox.askyesno("Onay", f"{room_no} numaralı odayı silmek istediğinize emin misiniz?")
        if onay:
            rooms = FileManager.load_rooms()
            rooms = [r for r in rooms if r["room_no"] != room_no]
            FileManager.save_rooms(rooms)
            messagebox.showinfo("Başarılı", "Oda sistemden silindi.")
            self.odalari_yukle()