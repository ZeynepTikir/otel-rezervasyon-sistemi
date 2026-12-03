#Oda ve Rezervasyon sınıflarının/nesnelerinin bulunacağı dosyadır.

class Oda:
    def __init__(self, room_no, oda_tipi, kapasite, gecelik_fiyat):
        self.room_no = room_no
        self.oda_tipi = oda_tipi
        self.kapasite = kapasite
        self.gecelik_fiyat = gecelik_fiyat

    def sozluk_yap(self):
        """JSON'a kaydetmek için sözlüğe çevirir"""
        return {
            "room_no": self.room_no,
            "type": self.oda_tipi,
            "capacity": self.kapasite,
            "price": self.gecelik_fiyat
        }


class Rezervasyon:
    def __init__(self, rez_no, ad_soyad, telefon, room_no, giris_tarihi, cikis_tarihi, kisi_sayisi, toplam_ucret):
        self.rez_no = rez_no
        self.ad_soyad = ad_soyad
        self.telefon = telefon
        self.room_no = room_no
        self.giris_tarihi = giris_tarihi
        self.cikis_tarihi = cikis_tarihi
        self.kisi_sayisi = kisi_sayisi
        self.toplam_ucret = toplam_ucret

    def sozluk_yap(self):
        return {
            "rez_no": self.rez_no,
            "ad_soyad": self.ad_soyad,
            "telefon": self.telefon,
            "room_no": self.room_no,
            "giris_tarihi": self.giris_tarihi,
            "cikis_tarihi": self.cikis_tarihi,
            "kisi_sayisi": self.kisi_sayisi,
            "toplam_ucret": self.toplam_ucret
        }