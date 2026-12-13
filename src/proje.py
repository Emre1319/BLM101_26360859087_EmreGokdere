import os  # cls kodunu kullanabilmek için os modülünü kullanıyoruz

# Her bit numarasının hangi donanıma ait olduğunu tutan liste 
Donanimlar = ["Güç", "Wifi","Bluetooth", "Kamera", "Mikrofon", "GPS", "Hoparlör", "NFC"]

# 8 donanımın durumunu tek bir 8 bitlik sayıda tuttuğumuzu gösteriyor
durum = 0b00000000


# Bu fonksiyon ekranda donanımların güncel durumunu gösterir
def durumGosterge(durum):
    os.system("cls")  # ekranı temizler
    print("=" * 46)
    print(f'{"SANAL DONANIM DURUM PANELİ":^46}')  # başlığı ortalayarak yazmamızı sağlar
    print("=" * 46)

    # 0 dan 7 ye kadar her donanımın bitini tek tek kontrol eder
    for DonanimNo in range(8):
        # 1'i DonanimNo kadar sola kaydırıp o bite bakan bir maske yapar
        # & sonucu 1 ise donanım açıktır ve "✦ AÇIK" yazdırır eğer 0 ise "⟡ KAPALI" yazdırır
        if durum & (1<<DonanimNo):
            hal = "✦ AÇIK"
        else:
            hal = "⟡ KAPALI"
        # end="" ile alt satıra geçmeden yazar iki donanımı yan yana yazabilmemizi sağlar
        print(f" {DonanimNo} {Donanimlar[DonanimNo]:<10}: {hal:<8}",end="")

        # tek numaralı donanımdan sonra alt satıra geçmesini sağlar
        if DonanimNo % 2 == 1:
            print()
    print("-" * 46)
    # durumu 8 haneli ikilik ve onluk sayı olarak gösterir
    print(f" Durum: {durum:08b}   (Onluk: {durum})")
    print("=" * 46) # çizgi ile paneli ayırır
    print(" 1-Aç   2-Kapat   3-Ters Çevir   0-Çıkış") # kullanıcıya yapılması gereken işlemleri gösterir


# Bu fonksiyon seçilen donanımı açar
def donanimAc(durum, DonanimNo):
    maske = 1 << DonanimNo   # istenen bitin maskesi
    return durum | maske     # OR işlemi seçilen biti 1 yapar


# Bu fonksiyon seçilen donanımı kapatır
def donanimKapat(durum, DonanimNo):
    maske = 1 << DonanimNo   # istenen bitin maskesi
    return durum & ~maske    # ~ maskeyi ters çevirir & ile seçilen biti 0 a çevirir 


# Bu fonksiyon seçilen donanımın durumunu tersine çevirir (açıksa kapatır, kapalıysa açar)
def donanimTerscevir(durum, DonanimNo):
    maske = 1 << DonanimNo   # istenen bitin maskesi
    return durum ^ maske     # XOR seçilen biti tersine çevirir


# Bu fonksiyon kullanıcıdan 0-7 arasında geçerli bir donanım numarası alana kadar tekrar sorar
def numaraFix():
    while True:
        kullaniciVeri = input("Durumunu Değiştirmek İstediğiniz Donanımın Numarasını Giriniz (0-7):")
        # isdigit() harf ve eksi sayı girilmesini engeller ve <= 7 ile girdilicek sayının 7 den büyük olmasını engeller
        if kullaniciVeri.isdigit() and int(kullaniciVeri) <= 7 :
            return int(kullaniciVeri)
        print("Geçersiz giriş. Lütfen 0-7 arasında bir sayı giriniz.")


# Ana döngü: kullanıcı 0'a basıp çıkana kadar program çalışmaya devam eder
while True:
    durumGosterge(durum)  # her turda güncel paneli gösterir
    islemSecimi = input("Yapmak İstediğiniz İşlemi Seçiniz:")

    if islemSecimi == "0":
        break  # döngüden çıkar programı durdurur
    elif islemSecimi == "1":
        DonanimNo = numaraFix()
        durum = donanimAc(durum, DonanimNo)  # yeni durumu kaydeder (acma)
    elif islemSecimi == "2":
        DonanimNo = numaraFix()
        durum = donanimKapat(durum, DonanimNo) # yeni durumu kaydeder (kapama)
    elif islemSecimi == "3":
        DonanimNo = numaraFix()
        durum = donanimTerscevir(durum, DonanimNo) # yeni durumu kaydeder (ters cevirme)
    else :
        # 0-3 dışında bir şey girilirse uyarı verir ve Enter'a basılmasını bekler
        print("Geçersiz İşlem Seçimi. Lütfen 0-3 arasında bir seçim yapınız.")
        input("Devam Etmek İçin Entera Basın...")
