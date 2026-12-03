import tkinter as tk

from core.database import FileManager
from views.musteri.musteri_panel import MusteriPaneli
from views.theme import TEMA, buton_olustur, tema_uygula
from views.yonetici.yonetici_panel import YoneticiGirisSayfasi, YoneticiPaneli


class OtelUygulamasi(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Meridyen Otel Rezervasyon Sistemi")
        genislik = 850
        yukseklik = 650

        ekran_genislik = self.winfo_screenwidth()
        ekran_yukseklik = self.winfo_screenheight()

        x = max(0, (ekran_genislik - genislik) // 2)
        y = max(0, (ekran_yukseklik - yukseklik - 60) // 2)

        self.geometry(f"{genislik}x{yukseklik}+{x}+{y}")
        self.resizable(False, False)
        self.configure(bg=TEMA["bg"])

        tema_uygula(self)

        self.rooms = FileManager.load_rooms()
        self.reservations = FileManager.load_reservations()

        container = tk.Frame(self, bg=TEMA["bg"])
        container.pack(side="top", fill="both", expand=True)
        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)

        self.frames = {}

        # Tüm sayfaları sisteme kaydediyoruz
        for F in (AnaGirisSayfasi, MusteriPaneli, YoneticiGirisSayfasi, YoneticiPaneli):
            page_name = F.__name__
            frame = F(parent=container, controller=self)
            self.frames[page_name] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame("AnaGirisSayfasi")

    def show_frame(self, page_name):
        # Sayfa değiştiğinde otomatik verileri güncelleyelim
        if page_name == "YoneticiPaneli":
            self.frames["YoneticiPaneli"].odalari_yukle()
            self.frames["YoneticiPaneli"].rezervasyonlari_yukle()
            self.frames["YoneticiPaneli"].musterileri_yukle()
            self.frames["YoneticiPaneli"].istatistikleri_guncelle()

        frame = self.frames[page_name]
        frame.tkraise()


class AnaGirisSayfasi(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=TEMA["bg"])
        self.controller = controller

        kart = tk.Frame(
            self,
            bg=TEMA["card"],
            highlightbackground=TEMA["border_light"],
            highlightthickness=1,
            padx=44,
            pady=38,
        )
        kart.place(relx=0.5, rely=0.5, anchor="center")

        baslik = tk.Label(
            kart,
            text="Meridyen Otel Rezervasyon Sistemi",
            bg=TEMA["card"],
            fg=TEMA["text"],
            font=("Segoe UI", 20, "bold"),
        )
        baslik.pack()

        alt_metin = tk.Label(
            kart,
            text="Devam etmek istediğiniz paneli seçin.",
            bg=TEMA["card"],
            fg=TEMA["muted"],
            font=TEMA["font_body"],
        )
        alt_metin.pack(pady=(6, 26))

        btn_musteri = buton_olustur(
            kart,
            metin="Müşteri Paneli",
            komut=lambda: controller.show_frame("MusteriPaneli"),
            bg_renk=TEMA["secondary"],
            hover_renk=TEMA["secondary_hover"],
            font=("Segoe UI", 12, "bold"),
            padx=24,
            pady=12,
            width=22,
        )
        btn_musteri.pack(pady=(0, 12))

        btn_yonetici = buton_olustur(
            kart,
            metin="Yönetici Girişi",
            komut=lambda: controller.show_frame("YoneticiGirisSayfasi"),
            bg_renk=TEMA["primary"],
            hover_renk=TEMA["primary_hover"],
            font=("Segoe UI", 12, "bold"),
            padx=24,
            pady=12,
            width=22,
        )
        btn_yonetici.pack()


if __name__ == "__main__":
    app = OtelUygulamasi()
    app.mainloop()