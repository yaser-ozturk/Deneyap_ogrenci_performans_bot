# Selenium Google Forms Automator

Bu proje, Excel tabanlı verileri kullanarak çok sayfalı Google Formlarını otomatik olarak doldurmak için tasarlanmış bir Python otomasyon aracıdır. Manuel veri giriş yükünü ortadan kaldırarak hata payını minimize eder ve işlem hızını artırır.

---

## Öne Çıkan Özellikler

* **Çok Sayfalı Form Desteği:** Form aşamalarını algılayarak dinamik geçiş yapar.
* **Geniş Kontrol Desteği:** Text input, Dropdown (liste) ve Radio Button (seçim) alanlarını otomatik yönetir.
* **Veri Yönetimi:** Verileri doğrudan `.xlsx` (Excel) dosyalarından `pandas` kütüphanesi ile yüksek hızda okur.
* **İşlem Kaydı (Logging):** Doldurulan her form için `Kayitlar/` dizini altında `.txt` formatında arşiv oluşturur.
* **Stabilite Modu:** İşlem sırasında manuel müdahaleyi kısıtlayan geçici kilit mekanizması.

---

## Teknik Gereksinimler

Projenin çalışması için sisteminizde **Python 3.9+** ve güncel bir **Google Chrome** yüklü olmalıdır.

### Gerekli Kütüphaneler
```bash
pip install selenium webdriver-manager pandas openpyxl

## Proje YapısıPlaintext.
├── main.py                # Ana otomasyon mantığı ve Selenium kontrolleri
├── okuma_modul.py         # Veri işleme, Excel okuma ve loglama modülü
├── ogrenci_bilgi.xlsx     # Giriş verilerinin bulunduğu veri kaynağı
├── Kayitlar/              # Başarıyla tamamlanan işlemlerin kayıtları
└── README.md              # Proje dokümantasyonu

Veri Formatı (Excel)Otomasyonun doğru çalışması için ogrenci_bilgi.xlsx dosyası şu yapıda olmalıdır:
    Ad Soyad    TC No
    Ali Veli    12345678901
    Ayşe Yılmaz 10987654321

Not: Sistem iloc (indeks bazlı okuma) kullandığı için başlık satırı opsiyoneldir.


KullanımHazırlık: ogrenci_bilgi.xlsx dosyasını ana dizine kopyalayın.
Çalıştırma: Terminal üzerinden projeyi başlatın:Bashpython main.py
Onay: Program başladığında Başlamak için Enter'a basın... uyarısını bekleyin.
Akış: Sistem her kayıt için formu doldurur, onayınızı bekler veya otomatik olarak bir sonraki kayda geçer. 
Çalışma MantığıBaşlatma: webdriver-manager aracılığıyla en güncel Chrome sürücüsü otomatik yüklenir.
Veri Çekme: Excel dosyası pandas DataFrame yapısına aktarılır.
Otomasyon: * Form URL'si açılır.İlgili XPath'ler üzerinden alanlar bulunur ve veriler girilir.
Sayfa geçişleri (Next butonları) tetiklenir.
Kayıt: İşlem bitiminde ilgili kişinin verileri zaman damgasıyla kaydedilir.



Önemli NotlarXPath Güncelliği: Google Forms altyapısı güncellendiğinde main.py içerisindeki 
XPath tanımlarının kontrol edilmesi gerekebilir.
Sorumluluk: Bu araç eğitim ve verimlilik odaklıdır. 
Google hizmet şartlarına uygun kullanılması kullanıcının sorumluluğundadır.