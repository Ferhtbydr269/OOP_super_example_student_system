# 🎓 Öğrenci Yönetim Sistemi

Kapsamlı bir öğrenci yönetim sistemi. Python ile geliştirilmiş, kullanıcı dostu arayüze sahip.

## ✨ Özellikler

- **Öğrenci Ekleme**: Yeni öğrenci kayıtları oluşturma
- **Öğrenci Arama**: Numara, isim veya bölüme göre arama
- **Öğrenci Güncelleme**: Mevcut öğrenci bilgilerini düzenleme
- **Öğrenci Silme**: Öğrenci kayıtlarını silme
- **Listeleme**: Tüm öğrencileri görüntüleme
- **İstatistikler**: Bölüm ve yıl bazında dağılım
- **Veri Yönetimi**: JSON dosyasına kaydetme/yükleme
- **Kullanıcı Dostu Arayüz**: Menü tabanlı etkileşim

## 📋 Öğrenci Bilgileri

Her öğrenci için aşağıdaki bilgiler saklanır:

- Ad Soyad
- TC Kimlik Numarası
- Doğum Tarihi
- Adres
- Telefon
- E-posta
- Bölüm
- Fakülte
- Program (Lisans/Yüksek Lisans/Doktora)
- Kayıt Yılı
- Öğrenci Numarası

## 🚀 Kurulum ve Kullanım

### Gereksinimler

- Python 3.6 veya üzeri
- Standart Python kütüphaneleri (json, os)

### Çalıştırma

```bash
python main.py
```

### Dosya Yapısı

```
student/
├── main.py                      # Ana program
├── ogrenci.py                   # Öğrenci sınıfı
├── ogrenci_yonetim_sistemi.py   # Yönetim sistemi
├── menu.py                      # Kullanıcı arayüzü
├── ogrenciler.json              # Veri dosyası (otomatik oluşur)
└── README.md                    # Bu dosya
```

## 📖 Kullanım Kılavuzu

### Ana Menü

Program başlatıldığında ana menü görüntülenir:

```
╔══════════════════════════════════════════════════════════════════════════════╗
║                          ÖĞRENCİ YÖNETİM SİSTEMİ                           ║
╠══════════════════════════════════════════════════════════════════════════════╣
║                                                                              ║
║  1. Öğrenci Ekle                                                             ║
║  2. Öğrenci Ara                                                              ║
║  3. Öğrenci Güncelle                                                         ║
║  4. Öğrenci Sil                                                              ║
║  5. Tüm Öğrencileri Listele                                                  ║
║  6. İstatistikler                                                            ║
║  7. Verileri Kaydet                                                          ║
║  8. Verileri Yükle                                                           ║
║  9. Çıkış                                                                    ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
```

### Öğrenci Ekleme

1. Ana menüden "1" seçin
2. İstenen bilgileri sırasıyla girin
3. TC No ve Öğrenci No benzersiz olmalıdır
4. TC No 11 haneli sayı olmalıdır

### Öğrenci Arama

1. Ana menüden "2" seçin
2. Arama türünü seçin:
   - Öğrenci numarasına göre (tam eşleşme)
   - İsme göre (kısmi eşleşme desteklenir)
   - Bölüme göre (kısmi eşleşme desteklenir)

### Öğrenci Güncelleme

1. Ana menüden "3" seçin
2. Öğrenci numarasını girin
3. Güncellemek istediğiniz alanları doldurun
4. Boş bırakılan alanlar değişmez

### Veri Yönetimi

- **Otomatik Kaydetme**: Program kapatılırken veriler otomatik kaydedilir
- **Manuel Kaydetme**: Menüden "7" seçerek istediğiniz zaman kaydedebilirsiniz
- **Veri Yükleme**: Menüden "8" seçerek önceki verileri yükleyebilirsiniz

## 🔧 Teknik Detaylar

### Sınıf Yapısı

- **Ogrenci**: Öğrenci bilgilerini tutan veri sınıfı
- **OgrenciYonetimSistemi**: Öğrenci işlemlerini yöneten ana sınıf
- **Menu**: Kullanıcı arayüzünü yöneten sınıf

### Veri Depolama

Veriler JSON formatında `ogrenciler.json` dosyasında saklanır. Dosya otomatik olarak oluşturulur ve UTF-8 kodlaması kullanır.

### Hata Yönetimi

- TC No benzersizlik kontrolü
- Öğrenci No benzersizlik kontrolü
- Veri doğrulama
- Dosya okuma/yazma hata kontrolü
- Kullanıcı girişi doğrulama

## 🛡️ Güvenlik

- TC No formatı kontrolü (11 haneli sayı)
- Benzersizlik kontrolleri
- Güvenli dosya işlemleri
- Hata yakalama ve işleme

## 📝 Örnek Kullanım

1. **Öğrenci Ekleme**:
   ```
   Ad Soyad: Ahmet Yılmaz
   TC No: 12345678901
   Doğum Tarihi: 15/06/2000
   Bölüm: Bilgisayar Mühendisliği
   Öğrenci No: 2021001
   ```

2. **Arama**:
   ```
   İsme göre ara: "Ahmet"
   Sonuç: Ahmet ile başlayan tüm öğrenciler
   ```

3. **Güncelleme**:
   ```
   Öğrenci No: 2021001
   Telefon: 0532 123 45 67 (sadece telefon güncellenir)
   ```

## 🤝 Katkıda Bulunma

Bu proje eğitim amaçlı geliştirilmiştir. İyileştirme önerileri ve hata raporları kabul edilir.

## 📄 Lisans

Bu proje eğitim amaçlı geliştirilmiştir ve özgürce kullanılabilir.

---

**Not**: Program Türkçe karakter desteği ile geliştirilmiştir ve Windows/Linux/macOS sistemlerde çalışır.
