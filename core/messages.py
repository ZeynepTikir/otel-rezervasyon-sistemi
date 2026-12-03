class HataMesajlari:
    # Genel & Giriş
    GIRIS_HATALI = "Kullanıcı adı veya şifre hatalı!"

    # Oda İşlemleri
    ODA_NO_MEVCUT = "Bu oda numarası zaten sistemde mevcut! Lütfen farklı bir oda numarası girin."
    ODA_BULUNAMADI = "Belirtilen oda numarası sistemde bulunamadı!"
    ODA_SILINEMEZ_AKTIF_REZ = "Bu odaya ait aktif rezervasyon bulunduğu için oda silinemez!"
    ODA_SECILMEDI = "Lütfen işlem yapmak istediğiniz odayı seçin!"

    # Veri Tipi ve Sayısal Hatalar
    BOS_ALAN = "Lütfen tüm alanları boş bırakmayın!"
    SAYISAL_ODA_NO = "Oda Numarası alanına harf veya geçersiz karakter yazılamaz! Lütfen tam sayı giriniz."
    SAYISAL_KAPASITE = "Kapasite alanına harf veya geçersiz karakter yazılamaz! Lütfen tam sayı giriniz."
    SAYISAL_FIYAT = "Fiyat alanına harf veya geçerli olmayan bir değer yazılamaz! Lütfen sayısal bir değer giriniz."
    NEGATIF_DEGER = "Kapasite veya fiyat negatif (veya sıfır) olamaz!"

    # Tarih Hataları
    GECERSIZ_TARIH_FORMATI = "Geçersiz tarih formatı! Lütfen GG.AA.YYYY formatında giriniz (Örn: 15.06.2026)."
    CIKIS_GIRIS_KONTROL = "Çıkış tarihi giriş tarihinden sonra olmalıdır!"
    TARIH_CAKISMA = "Seçilen oda, belirtilen tarihler arasında başka bir rezervasyonla çakışıyor!"

    # Rezervasyon & Müşteri
    REZ_BULUNAMADI = "İptal edilmiş veya bulunamayan rezervasyon güncellenemez!"
    REZ_SECILMEDI = "Lütfen işlem yapmak istediğiniz rezervasyonu seçin!"
    KISI_KAPASITE_ASIMI = "Bu odanın kapasitesi müşteri kişi sayısından az!"