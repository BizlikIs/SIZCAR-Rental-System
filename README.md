# SIZCAR Elite Drive

SIZCAR Elite Drive, Python ve PyQt5 kullanılarak geliştirilmiş modern bir lüks araç kiralama masaüstü uygulamasıdır.

Uygulama; müşteri deneyimi, araç rezervasyon sistemi ve admin yönetim panelini tek bir masaüstü yapısında birleştirir. Rezervasyon yönetimi, kampanya sistemi, kullanıcı yönetimi, kalıcı veri yapısı ve premium koyu tema arayüzü içerir.

## Özellikler

* Müşteri ve admin paneli
* Araç listeleme ve rezervasyon sistemi
* Tarih ve saat bazlı araç uygunluk kontrolü
* Kampanya ve indirim yönetimi
* SQLite tabanlı kalıcı veri yapısı
* Profil ve belge yönetimi
* Yerel görsel ve asset sistemi
* Modern PyQt5 masaüstü arayüzü
* PyInstaller exe desteği

## Kullanılan Teknolojiler

* Python
* PyQt5
* SQLite
* PyInstaller

## Proje Yapısı

```bash id="4c4eqg"
main.py
arayuz.py
veritabani.py
assets/
main.spec
sizcar.sqlite3
```

## Kurulum

```bash id="m2b4nb"
pip install -r requirements.txt
```

## Uygulamayı Çalıştırma

```bash id="p6qgnx"
python main.py
```

## Exe Oluşturma

```bash id="3um2xa"
pyinstaller main.spec
```

## Demo Hesaplar

Müşteri Hesabı

```bash id="kx2hvu"
E-posta: demo@sizcar.local
Şifre: Demo1234
```

Admin Hesabı

```bash id="vh47rm"
E-posta: admin@sizcar.local
Şifre: Admin123
```

## Not

Bu proje; kullanıcı deneyimi, arayüz tasarımı ve rezervasyon yönetimi senaryolarına odaklanan masaüstü prototip uygulaması olarak geliştirilmiştir.

Sistem şu anda yerel SQLite veritabanı kullanmaktadır. Gerçek ödeme sistemi, SMS servisi veya harici API entegrasyonları bulunmamaktadır.
