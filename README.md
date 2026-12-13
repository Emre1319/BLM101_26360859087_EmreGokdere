# BLM101_26360859087_EmreGokdere# Sanal Donanım Durum Paneli

## Öğrenci Bilgileri

- **Ad Soyad:** Emre Gökdere
- **Öğrenci No:** 26360859087
- **Proje Konusu:** 3. Proje - Bilgisayar Mimarisi ve Bit Düzeyinde İşlemler
(Bit Maskeleme Paneli)

## Proje Konusu

**3. Proje - Bilgisayar Mimarisi ve Bit Düzeyinde İşlemler (Bit Maskeleme Paneli)**

Bu projede 8 tane donanımın açık mı kapalı mı olduğunu tek bir 8 bitlik sayının içinde tuttum. Her donanım bu sayının bir bitine denk geliyor. Donanımları açıp kapatmak için de bitwise operatörleri kullandım.

## Kurulum ve Çalıştırma

Programı çalıştırmak için Python 3.6 veya daha yeni bir sürüm lazım, çünkü kodda f-string kullandım. Ekstra bir kütüphane kurmaya gerek yok, sadece Python'un kendi içinde gelen `os` modülünü kullandım.

!!:Ekranı temizlemek için `cls` komutunu kullandığım için program Windows'ta düzgün çalışıyor.

Çalıştırmak için:

1. Repoyu indirin.
2. Proje klasöründe bir terminal açın.
3. Şu komutu yazın:

```bash
python src/proje.py
```

## Nasıl Kullanılır

Program ilk açıldığında bütün donanımlar kapalı oluyor (`00000000`). Ekrana şöyle bir panel geliyor:

```
==============================================
          SANAL DONANIM DURUM PANELİ
==============================================
 0 Güç       : ⟡ KAPALI 1 Wifi      : ⟡ KAPALI
 2 Bluetooth : ⟡ KAPALI 3 Kamera    : ⟡ KAPALI
 4 Mikrofon  : ⟡ KAPALI 5 GPS       : ⟡ KAPALI
 6 Hoparlör  : ⟡ KAPALI 7 NFC       : ⟡ KAPALI
----------------------------------------------
 Durum: 00000000   (Onluk: 0)
==============================================
 1-Aç   2-Kapat   3-Ters Çevir   0-Çıkış
```

Menüdeki seçenekler:

- **1:** Seçilen donanımı açar
- **2:** Seçilen donanımı kapatır
- **3:** Seçilen donanım açıksa kapatır, kapalıysa açar
- **0:** Programdan çıkar

İşlemi seçtikten sonra program 0 ile 7 arasında bir donanım numarası istiyor. İşlem bitince panel yeni haliyle tekrar ekrana geliyor.

## Projenin Mantığı

### Donanımları tek sayıda tutmak

`durum` değişkeni 8 bitlik bir sayı ve her biti bir donanımı temsil ediyor. Bit 1 ise donanım açık, 0 ise kapalı.

```
Bit no :  7    6     5    4    3     2     1    0
Donanım: NFC  Hop.  GPS  Mik. Kam.  Blue. Wifi Güç
```

### Maske

Bir donanımla işlem yapmadan önce sadece o donanımın bitinin 1 olduğu bir maske oluşturuyorum:

```python
maske = 1 << DonanimNo
```

`<<` operatörü 1'i sola kaydırıp istediğim bitin yerine getiriyor. Örneğin Kamera 3 numara olduğu için `1 << 3` işleminin sonucu `00001000` oluyor.

### Fonksiyonlar

- **`durumGosterge(durum)`**: Ekranı temizleyip paneli çiziyor. Her donanım için `durum & (1 << DonanimNo)` ile o bitin 1 olup olmadığına bakıyor ve AÇIK ya da KAPALI yazıyor. En altta da durumu ikilik ve onluk olarak gösteriyor.
- **`donanimAc(durum, DonanimNo)`**: OR ile ilgili biti 1 yapıyor.
- **`donanimKapat(durum, DonanimNo)`**: Maskeyi NOT ile ters çevirip AND yapıyor, böylece ilgili bit 0 oluyor.
- **`donanimTerscevir(durum, DonanimNo)`**: XOR ile ilgili biti tersine çeviriyor.
- **`numaraFix()`**: Kullanıcı 0-7 arasında düzgün bir sayı girene kadar tekrar tekrar soruyor. Harf ya da yanlış bir sayı girilirse uyarı veriyor.


### Programın akışı

1. `durum` 0 ile başlıyor, hepsi kapalı şekilde
2. `while True` döngüsünün içinde:
   - Panel ekranda gözüküyor
   - Kullanıcıdan bir işlem seçmesi isteniyor
   - Seçilen işleme göre `numaraFix()` ile donanım numarası alınıyor ve seçilen işlem uygulanıyor
   - Fonksiyondan dönen yeni değer `durum` değişkenine kaydediliyor ve durum panelinde 'AÇIK' , 'KAPALI' şeklinde yazdırıyor
3. Kullanıcı 0 girince `break` ile döngüden çıkılıyor ve program duruyor
