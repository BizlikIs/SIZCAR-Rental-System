# SIZCAR Uygulama Dokümantasyonu

## Proje Amacı

SIZCAR, lüks araç kiralama senaryosu için hazırlanmış PyQt5 tabanlı masaüstü bir prototiptir.

Uygulama müşteri deneyimi ve admin yönetim panelini tek exe içinde sunar.

Müşteri tarafı araç keşfi, rezervasyon, kampanya, profil, belge ve destek akışlarını içerir.

Admin tarafı araç, kullanıcı ve kampanya yönetimini içerir.

Veriler yerel SQLite veritabanında saklanır.

Görseller yerel `assets` klasörü üzerinden okunur.

Exe sürümünde veri ve assetler kalıcı kullanıcı klasöründe tutulur.

## Teknoloji Özeti

Python ana geliştirme dilidir.

PyQt5 masaüstü arayüz kütüphanesidir.

SQLite yerel veritabanı olarak kullanılır.

PyInstaller exe paketleme için desteklenir.

Markdown proje dokümantasyonu için kullanılır.

Uygulama koyu, premium ve yüksek kontrastlı bir arayüz teması kullanır.

## Ana Dosyalar

`main.py` uygulamanın giriş noktasıdır.

`main.py` exe ve kaynak kod çalıştırma yollarını ayırır.

`main.py` kalıcı veri klasörünü hazırlar.

`main.py` paket içindeki görselleri kalıcı asset klasörüne kopyalar.

`arayuz.py` tüm PyQt5 ekranlarını ve stil kurallarını içerir.

`veritabani.py` SQLite şema, seed ve iş mantığı işlemlerini içerir.

`main.spec` PyInstaller paketleme tanımıdır.

`assets/` varsayılan araç ve avatar görsellerini içerir.

`sizcar.sqlite3` geliştirme ortamı veritabanıdır.

## Exe ve Kalıcı Veri

Exe tek dosya olarak paketlendiğinde geçici klasörden çalışabilir.

Bu nedenle veritabanı exe klasörüne yazılırsa veri kaybı yaşanabilir.

SIZCAR bunu kalıcı kullanıcı klasörüyle çözer.

Windows üzerinde veri klasörü `%LOCALAPPDATA%/SIZCAR` altındadır.

Kalıcı veritabanı `%LOCALAPPDATA%/SIZCAR/sizcar.sqlite3` dosyasıdır.

Kalıcı görsel klasörü `%LOCALAPPDATA%/SIZCAR/assets` klasörüdür.

Paket içindeki varsayılan görseller ilk açılışta kalıcı klasöre kopyalanır.

Kullanıcının yüklediği profil ve araç görselleri korunur.

Uygulama kapanıp açıldığında rezervasyonlar ve ayarlar silinmez.

## Paketleme

PyInstaller için `main.spec` kullanılmalıdır.

Önerilen komut:

```bash
pyinstaller main.spec
```

`main.spec` dosyası `assets` klasörünü exe içine dahil eder.

Exe adı `sizcar_EXE` olarak ayarlanmıştır.

Console penceresi kapalıdır.

Yeni exe oluşturulmadan eski exe dosyası eski davranışı göstermeye devam eder.

Kod değişikliklerinden sonra exe mutlaka yeniden paketlenmelidir.

## Demo Giriş Bilgileri

Demo müşteri e-postası `demo@sizcar.local` değeridir.

Demo müşteri şifresi `Demo1234` değeridir.

Demo müşteri görünen adı `Demo Müşteri` değeridir.

Demo admin e-postası `admin@sizcar.local` değeridir.

Demo admin şifresi `Admin123` değeridir.

Eski `emre@sizcar.local` demo hesabı otomatik olarak yeni demo hesaba taşınır.

## Yetki Sistemi

Kullanıcılar `customer`, `elite` veya `admin` rolüne sahip olabilir.

Standart müşteri temel müşteri paneline erişir.

Elite müşteri kampanya ve ayrıcalık senaryoları için kullanılır.

Admin kullanıcı yönetim paneline erişir.

Admin panelindeki kullanıcı listesi artık admin yapılan kullanıcıları gizlemez.

Bir kullanıcı admin yapılınca hesap silinmez.

Aynı e-posta ile tekrar kayıt yapılamaması hesabın veritabanında durduğunu gösterir.

Admin yapılan kullanıcı aynı şifreyle admin paneline giriş yapabilir.

Müşteri giriş modunda admin hesabı girilirse sistem hesabı doğru role yönlendirir.

Admin kendi hesabını kullanıcı listesinden yönetemez.

Bu, yanlışlıkla kendi yetkisini bozmasını engeller.

## Müşteri Paneli

Sol menüde Kokpit, Filo & Rezervasyon, Sürüşlerim, Ayrıcalıklar, Profil ve Concierge bölümleri bulunur.

Sürüşlerim menüsündeki sabit `1` sayacı kaldırılmıştır.

Sayaç işlevsiz olduğu için arayüzden temizlenmiştir.

Kokpit ekranı öne çıkan araçları gösterir.

Filo ekranı araç arama ve filtreleme sağlar.

Rezervasyon akışı üç adımdan oluşur.

Birinci adım tarih ve konum seçimidir.

İkinci adım ekstra hizmet seçimidir.

Üçüncü adım ödeme ekranıdır.

Rezervasyon adım başlıkları artık aynı dikey hizada görünür.

## Araç ve Rezervasyon Akışı

Araç kartlarında görsel, model, fiyat ve temel bilgiler gösterilir.

Araç detay ekranı daha kapsamlı araç bilgisi sunar.

Rezervasyon ekranında günlük ücret, süre, ek hizmet ve toplam tutar hesaplanır.

Alış ve iade seçimlerinde tarih yanında saat alanı da bulunur.

Saat seçenekleri 09:00 ile 20:00 arasında 30 dakikalık aralıklarla sunulur.

Kiralama süresi tarih ve saat birlikte değerlendirilerek hesaplanır.

Kampanya indirimi varsa toplam tutara uygulanır.

Rezervasyon oluşturmak için belge doğrulaması gerekir.

Sistem aynı aracı çakışan tarih-saat aralığında ikinci kez kiralatmaz.

Uygunluk hesabında `Aktif` ve `Onaylandi` rezervasyonlar dolu sayılır.

`Iptal` ve `Tamamlandi` rezervasyonlar uygunluk hesabında engel oluşturmaz.

Çakışma kuralı `[alış, iade)` mantığıyla çalışır.

Yani araç iade saatinden itibaren yeniden müsait kabul edilir.

Araç doluysa rezervasyon kaydı açılmaz ve kullanıcıya en erken müsait tarih-saat gösterilir.

Süre uzatma işlemi de sonraki rezervasyonlarla çakışmayacak şekilde kontrol edilir.

Aktif kiralama Sürüşlerim ekranında izlenebilir.

Geçmiş kiralamalar tablo olarak gösterilir.

Geçmiş işlemler CSV olarak dışa aktarılabilir.

## Profil ve Belgeler

Kullanıcı profil bilgilerini güncelleyebilir.

Profil fotoğrafı dosya seçiciyle değiştirilebilir.

Seçilen profil fotoğrafı `assets/uploads` altına kopyalanır.

Profil fotoğrafı anında arayüze yansır.

TC alanı prototip için sadece 11 rakam kontrolü yapar.

Ehliyet alanı prototip için sadece 6 rakam kontrolü yapar.

Gerçek kişisel belge bilgisi tutmak gerekmez.

Örnek demo TC: `11111111111`

Örnek demo ehliyet: `123456`

Belge bilgileri kaydedildikten sonra alanlar kilitlenir.

## Kampanyalar

Müşteri aktif kampanyaları Ayrıcalıklar bölümünde görür.

Kampanya kodu panoya kopyalanabilir.

Admin kampanya adı, açıklama, hedef kitle, kategori, tarih ve indirim oranı belirleyebilir.

Aktif kampanyalar admin tarafında sade kart düzeninde listelenir.

Kampanya silme işlemi admin panelinden yapılır.

## Admin Paneli

Dashboard genel özetleri gösterir.

Araç yönetimi yeni araç ekleme ve düzenleme sağlar.

Araç görselleri dosya seçiciyle yüklenir.

Yüklenen araç görselleri kalıcı upload klasörüne kopyalanır.

Kullanıcı yönetimi rol ve durum işlemlerini içerir.

Kullanıcı aktif veya pasif yapılabilir.

Rol değişiklikleri kaydedildiğinde kullanıcı listede kalır.

Admin yapılan kullanıcı artık kaybolmuş gibi görünmez.

Kampanya yönetimi yeni kampanya oluşturma ve silme işlemlerini sağlar.

## Pencere Başlığı

Ana pencere başlığından `GOD MODE` ifadesi kaldırılmıştır.

Yeni başlık `SIZCAR - Elite Drive Experience` değeridir.

Bu değişiklik uygulamayı daha temiz ve sunuma uygun gösterir.

## Veri Modeli

`users` kullanıcı, rol, durum, profil, belge ve avatar bilgilerini tutar.

`cars` araç marka, model, kategori, fiyat ve görsel bilgisini tutar.

`reservations` kiralama tarihleri, lokasyon, toplam tutar ve durum bilgisini tutar.

`reservations.pickup_time` alış saatini tutar.

`reservations.dropoff_time` iade saatini tutar.

Eski veritabanları açılırken bu saat alanları otomatik eklenir.

Eski rezervasyonlara güvenli varsayılan saat olarak `10:00` atanır.

`campaigns` kampanya hedefi, kategori, tarih ve indirim bilgisini tutar.

`notifications` kullanıcı bildirimlerini tutar.

`support_messages` concierge destek mesajlarını tutar.

`payment_methods` demo ödeme yöntemlerini tutar.

`documents` belge doğrulama durumlarını tutar.

## Testler

`test_permission_system.py` yetki yükseltme ve kullanıcı görünürlüğünü kontrol eder.

`test_ui_regressions.py` menü sayacı, pencere başlığı ve rezervasyon adım hizasını kontrol eder.

`test_car_availability.py` aynı araçta çifte rezervasyon engelini, sınır saatlerini ve migration davranışını kontrol eder.

`test_booking_ui_availability.py` rezervasyon penceresindeki saat seçim alanlarını kontrol eder.

Önerilen kontrol komutları:

```bash
python test_permission_system.py
python test_ui_regressions.py
python test_car_availability.py
python test_booking_ui_availability.py
python -m py_compile main.py arayuz.py veritabani.py
```

## Bilinen Sınırlar

Gerçek ödeme entegrasyonu yoktur.

Gerçek TC veya ehliyet servisi entegrasyonu yoktur.

Canlı harita veya GPS takibi yoktur.

SMS veya e-posta gönderimi yoktur.

Uzak sunucu ve çok kullanıcılı eşzamanlı veri yapısı yoktur.

Bu sınırlar prototip kapsamı için bilinçli olarak bırakılmıştır.

## Son Durum

Sabit Sürüşlerim sayacı kaldırılmıştır.

Admin yetki sistemi kullanıcıyı gizlemeyecek şekilde düzeltilmiştir.

Admin yapılan kullanıcı doğru panelden giriş yapabilir.

Pencere başlığı temizlenmiştir.

Rezervasyon adım başlıkları hizalanmıştır.

Saatli araç uygunluk kontrolü eklenmiştir.

Aynı araç aynı tarih-saat aralığında ikinci kez kiralanamaz.

Araç doluysa kullanıcıya en erken müsait tarih-saat bilgisi gösterilir.

Exe için asset paketleme dosyası eklenmiştir.

Kalıcı veri yapısı `main.py` içinde korunmaktadır.

Uygulama sunum ve prototip kullanımına daha uygun hale getirilmiştir.
