# 🐍 Python Öğrenme Rehberi - Öğrenci Yönetim Sistemi

Bu rehber, öğrenci yönetim sistemindeki kodları anlayarak Python öğrenmenize yardımcı olacak.

---

## 📚 1. TEMEL KAVRAMLAR

### 🔹 Sınıf (Class) Nedir?

```python
class Ogrenci:  # Sınıf tanımlama
```

**Açıklama:**
- `class` kelimesi: Yeni bir sınıf oluşturmak için kullanılır
- Sınıf: Benzer özelliklere sahip nesneler için şablon
- Örnek: Öğrenci sınıfı → her öğrenci nesnesinin ad, soyad, numara vs. olur

**Neden Kullanılır:**
- Kodları organize etmek için
- Aynı türdeki verileri gruplamak için
- Tekrar kullanılabilir kod yazmak için

### 🔹 Yapıcı Metod (__init__)

```python
def __init__(self, ad_soyad, tc_no, dogum_tarihi, adres, telefon, e_posta, 
             bolum, fakulte, program, kayit_yili, ogrenci_no):
    self.ad_soyad = ad_soyad
    self.tc_no = tc_no
    # ... diğer atamalar
```

**Satır Satır Açıklama:**

1. `def __init__(self, ...):`
   - `def`: Fonksiyon tanımlamak için kullanılan kelime
   - `__init__`: Özel metod - nesne oluşturulduğunda otomatik çalışır
   - `self`: Nesnenin kendisi (her metotta ilk parametre olmalı)
   - Diğer parametreler: Dışarıdan alınacak veriler

2. `self.ad_soyad = ad_soyad`
   - `self.ad_soyad`: Nesnenin özelliği (attribute)
   - `= ad_soyad`: Parametre değerini nesnenin özelliğine ata
   - Bu sayede her öğrenci nesnesinin kendi ad_soyad'ı olur

**Kullanım Örneği:**
```python
# Yeni öğrenci oluşturma
ogrenci1 = Ogrenci("Ahmet Yılmaz", "12345678901", "01/01/2000", 
                   "İstanbul", "0532 123 45 67", "ahmet@email.com",
                   "Bilgisayar Müh.", "Mühendislik", "Lisans", "2020", "2020001")
```

### 🔹 String Representation (__str__)

```python
def __str__(self):
    """Öğrenci bilgilerini string olarak döndürür"""
    return f"""
╔══════════════════════════════════════════════════════════════════════════════╗
║ Ad Soyad      : {self.ad_soyad:<58} ║
║ TC No         : {self.tc_no:<58} ║
# ... diğer bilgiler
╚══════════════════════════════════════════════════════════════════════════════╝
    """
```

**Açıklama:**
- `__str__`: Nesne yazdırıldığında ne gösterileceğini belirler
- `f"""..."""`: F-string - değişkenleri metin içine gömme
- `{self.ad_soyad:<58}`: Değişkeni 58 karakter genişliğinde sola yasla
- `return`: Fonksiyondan değer döndürmek için

**Kullanım:**
```python
print(ogrenci1)  # __str__ metodunu otomatik çağırır
```

### 🔹 Sözlük Dönüştürme (to_dict)

```python
def to_dict(self):
    """Öğrenci bilgilerini sözlük olarak döndürür"""
    return {
        'ad_soyad': self.ad_soyad,
        'tc_no': self.tc_no,
        'dogum_tarihi': self.dogum_tarihi,
        # ... diğer alanlar
    }
```

**Açıklama:**
- Nesnenin özelliklerini sözlük (dictionary) formatına çevirir
- `{}`: Sözlük oluşturma
- `'anahtar': değer`: Sözlük elemanı
- JSON dosyasına kaydetmek için kullanılır

### 🔹 Sınıf Metodu (@classmethod)

```python
@classmethod
def from_dict(cls, data):
    """Sözlükten öğrenci nesnesi oluşturur"""
    return cls(
        data['ad_soyad'],
        data['tc_no'],
        # ... diğer veriler
    )
```

**Açıklama:**
- `@classmethod`: Dekoratör - metodun sınıf metodu olduğunu belirtir
- `cls`: Sınıfın kendisi (self yerine)
- `data['ad_soyad']`: Sözlükten değer alma
- JSON dosyasından veri yüklemek için kullanılır

---

## 🔧 2. YÖNETİM SİSTEMİ KAVRAMLARI

### 🔹 Modül İçe Aktarma (Import)

```python
import json
import os
from datetime import datetime
from ogrenci import Ogrenci
```

**Açıklama:**
- `import json`: JSON işlemleri için
- `import os`: İşletim sistemi işlemleri için
- `from ... import ...`: Belirli sınıf/fonksiyonu içe aktar

### 🔹 Liste Kullanımı

```python
def __init__(self, dosya_adi="ogrenciler.json"):
    self.ogrenciler = []  # Boş liste oluştur
```

**Liste İşlemleri:**
```python
# Eleman ekleme
self.ogrenciler.append(ogrenci)

# Eleman silme
silinen = self.ogrenciler.pop(i)

# Liste uzunluğu
len(self.ogrenciler)

# Liste döngüsü
for ogrenci in self.ogrenciler:
    print(ogrenci.ad_soyad)
```

### 🔹 Koşul İfadeleri (if/else)

```python
def ogrenci_ekle(self, ogrenci):
    # Öğrenci numarası kontrolü
    for mevcut_ogrenci in self.ogrenciler:
        if mevcut_ogrenci.ogrenci_no == ogrenci.ogrenci_no:
            return False, "Bu numara zaten kullanımda!"
    
    # Başarılı ekleme
    self.ogrenciler.append(ogrenci)
    return True, "Öğrenci eklendi!"
```

**Açıklama:**
- `if koşul:`: Eğer koşul doğruysa çalışır
- `==`: Eşitlik kontrolü
- `return`: İki değer döndürme (başarı durumu, mesaj)

### 🔹 Döngüler (for/while)

```python
# For döngüsü - liste elemanlarında gezinme
for ogrenci in self.ogrenciler:
    if ogrenci.ogrenci_no == aranan_no:
        return ogrenci

# Enumerate - indeks ile birlikte
for i, ogrenci in enumerate(self.ogrenciler):
    if ogrenci.ogrenci_no == silinecek_no:
        self.ogrenciler.pop(i)
        break
```

### 🔹 String İşlemleri

```python
def ogrenci_isim_ara(self, isim):
    bulunan_ogrenciler = []
    isim = isim.lower()  # Küçük harfe çevir
    
    for ogrenci in self.ogrenciler:
        if isim in ogrenci.ad_soyad.lower():  # İçinde geçiyor mu?
            bulunan_ogrenciler.append(ogrenci)
    
    return bulunan_ogrenciler
```

**String Metodları:**
- `.lower()`: Küçük harfe çevir
- `.upper()`: Büyük harfe çevir
- `.strip()`: Başındaki/sonundaki boşlukları sil
- `in`: Bir string başka string içinde var mı?

### 🔹 Hata Yakalama (try/except)

```python
def dosyaya_kaydet(self):
    try:
        # Riskli kod
        with open(self.dosya_adi, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        return True, "Başarıyla kaydedildi!"
    
    except Exception as e:
        # Hata durumunda çalışır
        return False, f"Hata: {str(e)}"
```

**Açıklama:**
- `try:`: Riskli kodu dene
- `except Exception as e:`: Hata yakalandığında çalışır
- `with open():`: Dosyayı güvenli şekilde aç/kapat

---

## 🖥️ 3. KULLANICI ARAYÜZÜ KAVRAMLARI

### 🔹 Input/Output

```python
# Kullanıcıdan veri alma
ad_soyad = input("Ad Soyad: ").strip()

# Ekrana yazdırma
print("✅ Başarıyla eklendi!")
print(f"Toplam öğrenci: {len(self.ogrenciler)}")
```

### 🔹 Ekran Temizleme

```python
import os

def ekrani_temizle(self):
    os.system('cls' if os.name == 'nt' else 'clear')
```

**Açıklama:**
- `os.name == 'nt'`: Windows kontrolü
- `cls`: Windows komutı
- `clear`: Linux/Mac komutı

### 🔹 While Döngüsü

```python
def calistir(self):
    while self.calisir:  # self.calisir True olduğu sürece
        self.ana_menu_goster()
        secim = input("Seçim: ")
        
        if secim == "1":
            self.ogrenci_ekle_menu()
        elif secim == "9":
            self.cikis()  # self.calisir = False yapar
```

---

## 📁 4. DOSYA İŞLEMLERİ

### 🔹 JSON Kaydetme

```python
def dosyaya_kaydet(self):
    try:
        data = []
        # Tüm öğrencileri sözlüğe çevir
        for ogrenci in self.ogrenciler:
            data.append(ogrenci.to_dict())
        
        # Dosyaya yaz
        with open(self.dosya_adi, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
            
        return True, "Kaydedildi!"
    except Exception as e:
        return False, f"Hata: {e}"
```

### 🔹 JSON Yükleme

```python
def dosyadan_yukle(self):
    try:
        if os.path.exists(self.dosya_adi):  # Dosya var mı?
            with open(self.dosya_adi, 'r', encoding='utf-8') as f:
                data = json.load(f)  # JSON'u oku
            
            self.ogrenciler = []
            for ogrenci_data in data:
                ogrenci = Ogrenci.from_dict(ogrenci_data)
                self.ogrenciler.append(ogrenci)
                
        return True, "Yüklendi!"
    except Exception as e:
        return False, f"Hata: {e}"
```

---

## 🎯 5. PROGRAMLAMA PRATİKLERİ

### 🔹 Fonksiyon Tasarımı

```python
def ogrenci_ekle(self, ogrenci):
    # 1. Girdi kontrolü
    if not ogrenci:
        return False, "Öğrenci boş olamaz!"
    
    # 2. İş mantığı
    for mevcut in self.ogrenciler:
        if mevcut.ogrenci_no == ogrenci.ogrenci_no:
            return False, "Numara zaten var!"
    
    # 3. İşlem
    self.ogrenciler.append(ogrenci)
    
    # 4. Sonuç döndürme
    return True, "Başarıyla eklendi!"
```

### 🔹 Hata Kontrolü

```python
# TC No kontrolü
if not tc_no or len(tc_no) != 11 or not tc_no.isdigit():
    print("❌ TC No 11 haneli sayı olmalıdır!")
    return

# Boşluk kontrolü
ad_soyad = input("Ad Soyad: ").strip()
if not ad_soyad:
    print("❌ Ad Soyad boş olamaz!")
    return
```

### 🔹 Kod Organizasyonu

```python
class Menu:
    def __init__(self):
        self.sistem = OgrenciYonetimSistemi()  # Bağımlılık
        self.calisir = True
    
    # Her işlem için ayrı metod
    def ogrenci_ekle_menu(self):
        # Sadece kullanıcı arayüzü
    
    def ogrenci_ara_menu(self):
        # Sadece arama arayüzü
```

---

## 🚀 6. KULLANIM ÖRNEKLERİ

### 🔹 Öğrenci Oluşturma

```python
# 1. Yeni öğrenci nesnesi oluştur
yeni_ogrenci = Ogrenci(
    "Ahmet Yılmaz",      # ad_soyad
    "12345678901",       # tc_no
    "15/06/2000",        # dogum_tarihi
    "İstanbul",          # adres
    "0532 123 45 67",    # telefon
    "ahmet@email.com",   # e_posta
    "Bilgisayar Müh.",   # bolum
    "Mühendislik",       # fakulte
    "Lisans",            # program
    "2020",              # kayit_yili
    "2020001"            # ogrenci_no
)

# 2. Sisteme ekle
sistem = OgrenciYonetimSistemi()
basari, mesaj = sistem.ogrenci_ekle(yeni_ogrenci)

# 3. Sonucu kontrol et
if basari:
    print(f"✅ {mesaj}")
else:
    print(f"❌ {mesaj}")
```

### 🔹 Arama İşlemi

```python
# İsme göre ara
bulunan_ogrenciler = sistem.ogrenci_isim_ara("Ahmet")

# Sonuçları göster
if bulunan_ogrenciler:
    for ogrenci in bulunan_ogrenciler:
        print(ogrenci)  # __str__ metodunu çağırır
else:
    print("Öğrenci bulunamadı!")
```

### 🔹 Güncelleme İşlemi

```python
# Öğrenci bilgilerini güncelle
guncellemeler = {
    'telefon': '0533 999 88 77',
    'e_posta': 'yeni@email.com'
}

basari, mesaj = sistem.ogrenci_guncelle("2020001", **guncellemeler)
print(mesaj)
```

---

## 🔍 7. DEBUGGING (HATA AYIKLAMA) İPUÇLARI

### 🔹 Print ile Debug

```python
def ogrenci_ekle(self, ogrenci):
    print(f"DEBUG: Eklenen öğrenci: {ogrenci.ad_soyad}")  # Debug
    
    for mevcut_ogrenci in self.ogrenciler:
        print(f"DEBUG: Kontrol edilen numara: {mevcut_ogrenci.ogrenci_no}")
        if mevcut_ogrenci.ogrenci_no == ogrenci.ogrenci_no:
            return False, "Numara zaten var!"
```

### 🔹 Tip Kontrolü

```python
# Değişken tipini kontrol et
print(f"tc_no tipi: {type(tc_no)}")
print(f"tc_no değeri: '{tc_no}'")
print(f"tc_no uzunluğu: {len(tc_no)}")
```

### 🔹 Yaygın Hatalar

1. **IndentationError**: Girinti hatası
   ```python
   # YANLIŞ
   if True:
   print("Merhaba")  # Girinti yok!
   
   # DOĞRU
   if True:
       print("Merhaba")  # 4 boşluk girinti
   ```

2. **NameError**: Tanımlanmamış değişken
   ```python
   # YANLIŞ
   print(ad_soyad)  # ad_soyad tanımlanmamış
   
   # DOĞRU
   ad_soyad = "Ahmet"
   print(ad_soyad)
   ```

3. **AttributeError**: Olmayan özellik
   ```python
   # YANLIŞ
   ogrenci.isim  # Öğrenci'de isim özelliği yok
   
   # DOĞRU
   ogrenci.ad_soyad  # Bu özellik var
   ```

---

## 📝 8. ALIŞTIRIMALAR

### 🔹 Başlangıç Seviyesi
1. Yeni bir öğrenci sınıfı özelliği ekleyin (örn: not_ortalamasi)
2. Öğrenci yaşını hesaplayan bir metod yazın
3. Sadece belirli bölümdeki öğrencileri listeleyen fonksiyon

### 🔹 Orta Seviye
1. Öğrenci notlarını saklayan ayrı bir sınıf oluşturun
2. En yüksek/en düşük notu bulan metodlar ekleyin
3. Öğrenci istatistiklerini grafik olarak gösteren fonksiyon

### 🔹 İleri Seviye
1. Veritabanı desteği ekleyin (SQLite)
2. Web arayüzü oluşturun (Flask)
3. Öğrenci fotoğrafı yükleme özelliği

---

## 🎓 SONUÇ

Bu rehberi kullanarak:
1. **Temel kavramları** öğrenin (sınıf, metod, değişken)
2. **Pratik yapın** - kodu değiştirerek deneyin
3. **Hata yapın** - hatalardan öğrenmek en iyisidir
4. **Kod okuyun** - başkalarının kodlarını inceleyin
5. **Proje yapın** - öğrendiklerinizi uygulayın

**Unutmayın:** Programlama öğrenmek sabır gerektirir. Her gün biraz pratik yaparak ilerleyin!

---

## 📚 ÖNERİLEN KAYNAKLAR

1. **Python.org** - Resmi dokümantasyon
2. **Codecademy Python** - İnteraktif öğrenme
3. **Python Crash Course** - Kitap önerisi
4. **Stack Overflow** - Soru-cevap sitesi
5. **GitHub** - Açık kaynak projeler

**İyi çalışmalar! 🚀**
