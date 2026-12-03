from datetime import datetime
import uuid

def tarih_dönüştür(tarih_str):
    """'YYYY-AA-GG' veya 'GG.AA.YYYY' formatındaki stringi datetime nesnesine çevirir."""
    for fmt in ("%Y-%m-%d", "%d.%m.%Y", "%d/%m/%Y"):
        try:
            return datetime.strptime(tarih_str.strip(), fmt)
        except ValueError:
            pass
    raise ValueError("Hatalı tarih formatı! Lütfen YYYY-AA-GG veya GG.AA.YYYY formatında giriniz.")

def tarih_çakışıyor_mu(giris1, cikis1, giris2, cikis2):
    """
    İki tarih aralığının çakışıp çakışmadığını kontrol eder.
    Çakışma Şartı: (Giriş1 < Çıkış2) VE (Çıkış1 > Giriş2)
    """
    return (giris1 < cikis2) and (cikis1 > giris2)

def benzersiz_rezervasyon_no():
    """Benzersiz (unique) 6 haneli rezervasyon numarası üretir."""
    return "REZ-" + str(uuid.uuid4().hex[:6]).upper()