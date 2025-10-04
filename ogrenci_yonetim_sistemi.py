# =============================================================================
# GEREKLİ MODÜLLER (IMPORTS)
# =============================================================================

import json  # JSON dosyalarıyla çalışmak için (veri kaydetme/yükleme)
import os    # İşletim sistemi işlemleri için (dosya varlık kontrolü)
from datetime import datetime  # Tarih/zaman işlemleri için (şu an kullanılmıyor, gelecek için)
from ogrenci import Ogrenci    # Kendi yazdığımız Ogrenci sınıfını içe aktar


# =============================================================================
# ANA SINIF: OgrenciYonetimSistemi
# =============================================================================
# Bu sınıf, öğrenci yönetiminin TÜM iş mantığını içerir
# (CRUD: Create-Read-Update-Delete işlemleri)
# =============================================================================

class OgrenciYonetimSistemi:
    """
    Öğrenci Yönetim Sistemi - İş Mantığı Katmanı (Business Logic Layer)
    
    Bu sınıf şunlardan sorumludur:
    1. Öğrenci listesini bellekte tutmak (RAM'de)
    2. Öğrenci ekleme, silme, güncelleme, arama işlemleri
    3. Verileri dosyaya kaydetme ve dosyadan yükleme
    4. İstatistik hesaplamaları
    """
    
    # CONSTRUCTOR (Yapıcı Metod)
    # ==========================
    # Yeni bir OgrenciYonetimSistemi nesnesi oluşturulduğunda çalışır
    
    def __init__(self, dosya_adi="ogrenciler.json"):
        """
        Yönetim sistemini başlatır
        
        Parametreler:
            dosya_adi (str): Verilerin kaydedileceği JSON dosyasının adı
                           Varsayılan: "ogrenciler.json"
        
        Bu metod:
        1. Boş bir öğrenci listesi oluşturur
        2. Dosya adını kaydeder
        3. Eğer dosya varsa, verileri yükler
        """
        
        # self.ogrenciler: Tüm öğrencileri tutan liste (list)
        # Başlangıçta boş bir liste [] oluşturulur
        # Her öğrenci bir Ogrenci nesnesidir
        self.ogrenciler = []  # [] → Boş liste
        
        # self.dosya_adi: JSON dosyasının adını tutar
        # Bu dosya, program kapandığında verileri kaydetmek için kullanılır
        self.dosya_adi = dosya_adi  # "ogrenciler.json"
        
        # Dosyadan verileri yükle (eğer dosya varsa)
        # Bu metod, constructor içinde otomatik çağrılır
        self.dosyadan_yukle()  # Metod çağrısı
    
    # ==========================================================================
    # METOD: ogrenci_ekle (CREATE işlemi)
    # ==========================================================================
    # CRUD'un "C"si: Create (Oluştur)
    # Sisteme yeni bir öğrenci ekler
    
    def ogrenci_ekle(self, ogrenci):
        """
        Sisteme yeni öğrenci ekler
        
        İşlem Adımları:
        1. Öğrenci numarasının benzersiz olup olmadığını kontrol et
        2. TC numarasının benzersiz olup olmadığını kontrol et
        3. Her şey uygunsa listeye ekle
        
        Parametreler:
            ogrenci (Ogrenci): Eklenecek öğrenci nesnesi
        
        Return:
            tuple: (basari, mesaj)
                basari (bool): True = başarılı, False = başarısız
                mesaj (str): Kullanıcıya gösterilecek açıklama mesajı
        
        Örnek:
            yeni_ogrenci = Ogrenci("Ali Veli", "12345678901", ...)
            basari, mesaj = sistem.ogrenci_ekle(yeni_ogrenci)
            if basari:
                print(mesaj)  # "Öğrenci başarıyla eklendi!"
        """
        
        # KONTROL 1: Öğrenci Numarası Benzersizliği
        # ==========================================
        # self.ogrenciler listesindeki her öğrenciyi kontrol et
        # for döngüsü: Liste içindeki her elemanı tek tek dolaş
        
        for mevcut_ogrenci in self.ogrenciler:
            # mevcut_ogrenci: Listede zaten var olan öğrenci
            # ogrenci: Yeni eklenmeye çalışılan öğrenci
            
            # Eğer öğrenci numarası zaten varsa
            if mevcut_ogrenci.ogrenci_no == ogrenci.ogrenci_no:
                # İşlemi durdur ve hata döndür
                # return: Fonksiyonu sonlandır ve değer döndür
                # Tuple döndürüyoruz: (False, "mesaj")
                return False, f"Bu öğrenci numarası ({ogrenci.ogrenci_no}) zaten kullanımda!"
                # Buraya geldiyse, fonksiyon biter, alt satırlar çalışmaz
        
        # KONTROL 2: TC Numarası Benzersizliği
        # =====================================
        # Aynı mantık, bu sefer TC numarası için
        
        for mevcut_ogrenci in self.ogrenciler:
            # Her mevcut öğrencinin TC'sini kontrol et
            if mevcut_ogrenci.tc_no == ogrenci.tc_no:
                # TC numarası zaten kullanılıyorsa, hata döndür
                return False, f"Bu TC numarası ({ogrenci.tc_no}) zaten kullanımda!"
        
        # EKLEME İŞLEMİ
        # ==============
        # Buraya geldiyse, tüm kontroller başarılıdır
        # append(): Listeye yeni eleman ekler (sonuna)
        self.ogrenciler.append(ogrenci)
        
        # Başarı mesajı döndür
        return True, "Öğrenci başarıyla eklendi!"
    
    # ==========================================================================
    # METOD: ogrenci_numara_ara (READ işlemi - TAM EŞLEŞME)
    # ==========================================================================
    # CRUD'un "R"si: Read (Okuma/Arama)
    # Öğrenci numarasına göre TAM EŞLEŞME ile arama yapar
    
    def ogrenci_numara_ara(self, ogrenci_no):
        """
        Öğrenci numarasına göre tam eşleşme ile arama yapar
        
        Parametreler:
            ogrenci_no (str): Aranacak öğrenci numarası
        
        Return:
            list: Bulunan öğrencilerin listesi (genelde 1 veya 0 eleman)
                Çünkü öğrenci numarası benzersizdir (unique)
        
        Not: Büyük/küçük harf duyarlı değil (case-insensitive)
        """
        # Boş bir liste oluştur - bulunanlar buraya eklenecek
        bulunan_ogrenciler = []
        
        # Tüm öğrencileri tek tek kontrol et
        for ogrenci in self.ogrenciler:
            # str(): Öğrenci numarasını string'e çevir (eğer sayıysa)
            # .lower(): Küçük harfe çevir ("ABC123" → "abc123")
            # Bu sayede büyük/küçük harf farkı olmaz
            
            if str(ogrenci.ogrenci_no).lower() == str(ogrenci_no).lower():
                # Eşleşme bulundu! Listeye ekle
                bulunan_ogrenciler.append(ogrenci)
        
        # Bulunan öğrencileri döndür (boş liste olabilir)
        return bulunan_ogrenciler
    
    # ==========================================================================
    # METOD: ogrenci_isim_ara (READ işlemi - KISMİ EŞLEŞME)
    # ==========================================================================
    # İsme göre KISMI EŞLEŞME ile arama yapar
    # Örnek: "ali" araması, "Ali Veli" ve "Veli Alioğlu"nu bulur
    
    def ogrenci_isim_ara(self, isim):
        """
        İsme göre kısmi eşleşme ile arama yapar
        
        Parametreler:
            isim (str): Aranacak isim (kısmi olabilir)
        
        Return:
            list: Bulunan öğrencilerin listesi
        
        Örnek:
            sistem.ogrenci_isim_ara("ali")
            → "Ali Veli", "Veli Ali", "Alican Yılmaz" hepsini bulur
        """
        # Boş liste oluştur
        bulunan_ogrenciler = []
        
        # Arama metnini küçük harfe çevir (case-insensitive arama)
        isim = isim.lower()
        
        # Her öğrenciyi kontrol et
        for ogrenci in self.ogrenciler:
            # "in" operatörü: Bir string başka bir string içinde mi?
            # Örnek: "ali" in "ali veli" → True
            # .lower(): Öğrenci ismini de küçük harfe çevir
            
            if isim in ogrenci.ad_soyad.lower():
                # Eşleşme var! Listeye ekle
                bulunan_ogrenciler.append(ogrenci)
        
        # Bulunanları döndür
        return bulunan_ogrenciler
    
    # ==========================================================================
    # METOD: ogrenci_bolum_ara (READ işlemi - KISMİ EŞLEŞME)
    # ==========================================================================
    # Bölüme göre KISMI EŞLEŞME ile arama yapar
    
    def ogrenci_bolum_ara(self, bolum):
        """
        Bölüme göre kısmi eşleşme ile arama yapar
        
        Parametreler:
            bolum (str): Aranacak bölüm (kısmi olabilir)
        
        Return:
            list: Bulunan öğrencilerin listesi
        
        Örnek:
            sistem.ogrenci_bolum_ara("bilgisayar")
            → "Bilgisayar Mühendisliği", "Bilgisayar Programcılığı" bulur
        """
        # Boş liste
        bulunan_ogrenciler = []
        
        # Arama metnini küçük harfe çevir
        bolum = bolum.lower()
        
        # Her öğrencinin bölümünü kontrol et
        for ogrenci in self.ogrenciler:
            # Bölüm adında arama metni geçiyor mu?
            if bolum in ogrenci.bolum.lower():
                bulunan_ogrenciler.append(ogrenci)
        
        return bulunan_ogrenciler
    
    # ==========================================================================
    # METOD: ogrenci_guncelle (UPDATE işlemi)
    # ==========================================================================
    # CRUD'un "U"su: Update (Güncelleme)
    # Mevcut bir öğrencinin bilgilerini değiştirir
    
    def ogrenci_guncelle(self, ogrenci_no, **kwargs):
        """
        Öğrenci bilgilerini günceller
        
        Bu metod, **kwargs kullanarak esnek parametre alır
        
        **kwargs Nedir?
        ---------------
        - "keyword arguments" kısaltması
        - İstediğiniz kadar isimli parametre gönderebilirsiniz
        - Bir dictionary gibi çalışır
        
        Örnek Kullanım:
            sistem.ogrenci_guncelle("12345", ad_soyad="Yeni İsim", telefon="555...")
            → kwargs = {'ad_soyad': 'Yeni İsim', 'telefon': '555...'}
        
        Parametreler:
            ogrenci_no (str): Güncellenecek öğrencinin numarası
            **kwargs: Güncellenecek alanlar (esnek)
                Örnek: ad_soyad="...", telefon="...", bolum="..."
        
        Return:
            tuple: (basari, mesaj)
        """
        
        # enumerate(): Liste elemanlarını hem index hem değer ile döndürür
        # i: index (sıra numarası: 0, 1, 2, ...)
        # ogrenci: o sıradaki öğrenci nesnesi
        
        for i, ogrenci in enumerate(self.ogrenciler):
            # Öğrenci numarasını kontrol et
            if str(ogrenci.ogrenci_no) == str(ogrenci_no):
                # Öğrenci BULUNDU! Güncelleme işlemine başla
                
                # GÜVENLİK: Hangi alanlar güncellenebilir?
                # =========================================
                # Sadece bu listedeki alanların güncellenmesine izin ver
                # Örneğin, bu listede olmayan bir alan güncellenemez
                
                guncellenebilir_alanlar = [
                    'ad_soyad',        # İsim değiştirilebilir
                    'tc_no',           # TC değiştirilebilir (ama kontrol gerekli)
                    'dogum_tarihi',    # Doğum tarihi değiştirilebilir
                    'adres',           # Adres değiştirilebilir
                    'telefon',         # Telefon değiştirilebilir
                    'e_posta',         # E-posta değiştirilebilir
                    'bolum',           # Bölüm değiştirilebilir
                    'fakulte',         # Fakülte değiştirilebilir
                    'program',         # Program değiştirilebilir
                    'kayit_yili'       # Kayıt yılı değiştirilebilir
                ]
                # Not: 'ogrenci_no' listede YOK - öğrenci numarası değiştirilemez!
                
                # ÖZEL KONTROL: TC Numarası Değişikliği
                # ======================================
                # Eğer TC numarası değiştiriliyorsa, benzersizliğini kontrol et
                
                if 'tc_no' in kwargs:  # kwargs dictionary'sinde 'tc_no' anahtarı var mı?
                    yeni_tc = kwargs['tc_no']  # Yeni TC numarasını al
                    
                    # Diğer öğrencileri kontrol et
                    for j, diger_ogrenci in enumerate(self.ogrenciler):
                        # i != j: Kendi kendini kontrol etme
                        # (Çünkü aynı öğrencinin TC'si kendisiyle eşleşir)
                        
                        if i != j and diger_ogrenci.tc_no == yeni_tc:
                            # Yeni TC başka birinde var! Hata döndür
                            return False, f"Bu TC numarası ({yeni_tc}) başka bir öğrenci tarafından kullanılıyor!"
                
                # GÜNCELLEME İŞLEMİ
                # ==================
                # kwargs.items(): Dictionary'deki her (anahtar, değer) çiftini döndürür
                # alan: güncellenen özelliğin adı (örn: "ad_soyad")
                # deger: yeni değer (örn: "Ali Veli")
                
                for alan, deger in kwargs.items():
                    # Sadece güncellenebilir alanlara izin ver
                    if alan in guncellenebilir_alanlar:
                        # setattr(): Bir nesnenin özelliğini dinamik olarak değiştirir
                        # setattr(nesne, "özellik_adı", yeni_değer)
                        # Örnek: setattr(ogrenci, "ad_soyad", "Yeni İsim")
                        #        → ogrenci.ad_soyad = "Yeni İsim" ile aynı
                        setattr(ogrenci, alan, deger)
                
                # Başarılı! Mesaj döndür
                return True, "Öğrenci bilgileri başarıyla güncellendi!"
        
        # For döngüsü bitti ama öğrenci bulunamadı
        return False, f"Öğrenci numarası {ogrenci_no} bulunamadı!"
    
    # ==========================================================================
    # METOD: ogrenci_sil (DELETE işlemi)
    # ==========================================================================
    # CRUD'un "D"si: Delete (Silme)
    # Bir öğrenciyi sistemden tamamen kaldırır
    
    def ogrenci_sil(self, ogrenci_no):
        """
        Öğrenciyi sistemden siler
        
        Parametreler:
            ogrenci_no (str): Silinecek öğrencinin numarası
        
        Return:
            tuple: (basari, mesaj)
        
        Not: Bu işlem GERİ ALINAMAZ! Dikkatli kullanılmalıdır.
        """
        
        # Liste içinde dolaş, index bilgisine ihtiyacımız var
        for i, ogrenci in enumerate(self.ogrenciler):
            # Öğrenciyi bul
            if str(ogrenci.ogrenci_no) == str(ogrenci_no):
                # BULUNDU! Şimdi sil
                
                # pop(i): Listeden i. indeksteki elemanı çıkarır VE döndürür
                # Bu işlem:
                # 1. Elemanı listeden kaldırır (liste kısalır)
                # 2. Kaldırılan elemanı geri döndürür (değişkene atayabiliriz)
                
                silinen_ogrenci = self.ogrenciler.pop(i)
                
                # Silinen öğrencinin ismini kullanarak bilgilendirici mesaj
                return True, f"{silinen_ogrenci.ad_soyad} adlı öğrenci başarıyla silindi!"
        
        # Döngü bitti, öğrenci bulunamadı
        return False, f"Öğrenci numarası {ogrenci_no} bulunamadı!"
    
    # ==========================================================================
    # METOD: tum_ogrencileri_listele (READ - Toplu)
    # ==========================================================================
    # Tüm öğrenci listesini döndürür
    
    def tum_ogrencileri_listele(self):
        """
        Sistemdeki tüm öğrencileri döndürür
        
        Return:
            list: Öğrenci nesnelerinin listesi
            
        Not: Bu metod doğrudan listeyi döndürür
             Listeyi değiştirirseniz, sistemdeki asıl liste de değişir!
             (Referans geçişi - Python'da listeler mutable'dır)
        """
        # self.ogrenciler listesini olduğu gibi döndür
        return self.ogrenciler
    
    # ==========================================================================
    # METOD: dosyaya_kaydet (Veri Kalıcılığı - Persistence)
    # ==========================================================================
    # Bellekteki (RAM) verileri diske (hard disk/SSD) kaydeder
    # Böylece program kapansa bile veriler kaybolmaz
    
    def dosyaya_kaydet(self):
        """
        Öğrenci verilerini JSON dosyasına kaydeder
        
        JSON (JavaScript Object Notation):
        - İnsan tarafından okunabilir metin formatı
        - Programlar arası veri alışverişi için yaygın kullanılır
        - Dictionary ve list yapılarını destekler
        
        Return:
            tuple: (basari, mesaj)
        
        İşlem Adımları:
        1. Her öğrenciyi dictionary'ye çevir (to_dict)
        2. Tüm dictionary'leri bir listeye koy
        3. Listeyi JSON formatında dosyaya yaz
        """
        
        # TRY-EXCEPT: Dosya işlemleri hata verebilir (disk dolu, izin yok vs.)
        try:
            # Boş bir liste oluştur - dictionary'ler buraya eklenecek
            data = []
            
            # Her öğrenciyi dictionary formatına çevir
            for ogrenci in self.ogrenciler:
                # ogrenci.to_dict(): Ogrenci nesnesini → dict'e çevirir
                # Çünkü JSON, Python nesnelerini değil dict/list/str/int gibi
                # temel tipleri destekler
                data.append(ogrenci.to_dict())
            
            # Artık data bir liste:
            # [
            #   {'ad_soyad': 'Ali Veli', 'tc_no': '...', ...},
            #   {'ad_soyad': 'Ayşe Yılmaz', 'tc_no': '...', ...},
            #   ...
            # ]
            
            # DOSYA AÇMA: with open() yapısı
            # ================================
            # with: Context Manager - dosyayı otomatik kapatır
            # open(dosya, mod, encoding):
            #   - dosya: self.dosya_adi ("ogrenciler.json")
            #   - mod: 'w' = write (yazma modu, dosya yoksa oluşturur)
            #   - encoding: 'utf-8' = Türkçe karakter desteği
            # as f: Dosya nesnesine 'f' adını ver
            
            with open(self.dosya_adi, 'w', encoding='utf-8') as f:
                # json.dump(): Python verisini JSON formatında dosyaya yazar
                # Parametreler:
                #   data: Kaydedilecek veri (list of dicts)
                #   f: Dosya nesnesi (açık dosya)
                #   ensure_ascii=False: Türkçe karakterleri koru (ş,ğ,ü,ç vb.)
                #   indent=2: Girintili yaz (okunabilirlik için)
                
                json.dump(data, f, ensure_ascii=False, indent=2)
            
            # with bloğu bittiğinde dosya otomatik kapanır
            
            # Başarılı! Mesaj döndür
            return True, f"Veriler {self.dosya_adi} dosyasına başarıyla kaydedildi!"
        
        # HATA YAKALAMA
        # ==============
        # Herhangi bir hata olursa (disk dolu, izin yok, vs.)
        except Exception as e:
            # e: Hata nesnesini tutar
            # str(e): Hata mesajını string'e çevirir
            return False, f"Dosyaya kaydetme hatası: {str(e)}"
    
    # ==========================================================================
    # METOD: dosyadan_yukle (Veri Yükleme)
    # ==========================================================================
    # Diskteki JSON dosyasından verileri okuyup belleğe (RAM) yükler
    # Program başlangıcında otomatik çağrılır (__init__ içinde)
    
    def dosyadan_yukle(self):
        """
        JSON dosyasından öğrenci verilerini yükler
        
        İşlem Adımları:
        1. Dosya var mı kontrol et
        2. Varsa dosyayı oku
        3. JSON verisini Python listesine çevir
        4. Her dictionary'yi Ogrenci nesnesine çevir
        5. Nesneleri self.ogrenciler listesine ekle
        
        Return:
            tuple: (basari, mesaj)
        """
        
        # TRY-EXCEPT: Dosya işlemleri hata verebilir
        try:
            # DOSYA VARLIK KONTROLÜ
            # ======================
            # os.path.exists(): Dosya veya klasör var mı kontrol eder
            # True: Dosya var
            # False: Dosya yok
            
            if os.path.exists(self.dosya_adi):
                # Dosya VAR! Yükleme işlemine devam et
                
                # DOSYA AÇMA (Okuma Modu)
                # ========================
                # 'r': read mode (okuma modu)
                # encoding='utf-8': Türkçe karakter desteği
                
                with open(self.dosya_adi, 'r', encoding='utf-8') as f:
                    # json.load(): JSON dosyasını okur ve Python verisine çevirir
                    # Dönen veri: Liste içinde dictionary'ler
                    # [
                    #   {'ad_soyad': '...', 'tc_no': '...'},
                    #   {'ad_soyad': '...', 'tc_no': '...'},
                    # ]
                    data = json.load(f)
                
                # Dosya with bloğu bitince otomatik kapandı
                
                # Mevcut listeyi temizle (baştan başla)
                self.ogrenciler = []
                
                # Her dictionary'yi Ogrenci nesnesine çevir
                for ogrenci_data in data:
                    # ogrenci_data: Bir öğrencinin tüm bilgilerini içeren dict
                    
                    # Ogrenci.from_dict(): classmethod
                    # Dictionary'den → Ogrenci nesnesi oluşturur
                    ogrenci = Ogrenci.from_dict(ogrenci_data)
                    
                    # Oluşturulan nesneyi listeye ekle
                    self.ogrenciler.append(ogrenci)
                
                # len(): Liste uzunluğu (eleman sayısı)
                return True, f"{len(self.ogrenciler)} öğrenci {self.dosya_adi} dosyasından yüklendi!"
            
            else:
                # Dosya YOK!
                # Bu normal bir durum (ilk çalıştırmada dosya olmaz)
                # Boş liste ile devam edilir (zaten __init__'te [] oluşturduk)
                return True, "Dosya bulunamadı, yeni bir liste oluşturuldu."
        
        # HATA YAKALAMA
        # ==============
        except Exception as e:
            # JSON parse hatası, bozuk dosya, vs.
            return False, f"Dosyadan yükleme hatası: {str(e)}"
    
    # ==========================================================================
    # METOD: istatistikler (Analiz ve Raporlama)
    # ==========================================================================
    # Sistemdeki veriler üzerinden istatistiksel hesaplamalar yapar
    
    def istatistikler(self):
        """
        Sistem istatistiklerini hesaplar ve döndürür
        
        Bu metod şunları hesaplar:
        1. Toplam öğrenci sayısı
        2. Bölümlere göre öğrenci dağılımı
        3. Kayıt yılına göre öğrenci dağılımı
        
        Return:
            dict: İstatistik bilgilerini içeren sözlük
                {
                    'toplam_ogrenci': int,
                    'bolum_dagilimi': {'Bilgisayar Müh.': 5, 'Makine Müh.': 3},
                    'yil_dagilimi': {'2020': 4, '2021': 4}
                }
        """
        
        # İSTATİSTİK 1: Toplam Öğrenci Sayısı
        # ====================================
        # len(): Listenin eleman sayısını döndürür
        toplam_ogrenci = len(self.ogrenciler)
        
        # İSTATİSTİK 2: Bölümlere Göre Dağılım
        # =====================================
        # Hangi bölümde kaç öğrenci var?
        # Örnek: {'Bilgisayar Müh.': 5, 'Makine Müh.': 3, ...}
        
        # Boş bir dictionary oluştur
        # Anahtar: Bölüm adı (str)
        # Değer: O bölümdeki öğrenci sayısı (int)
        bolum_dagilimi = {}
        
        # Her öğrencinin bölümünü kontrol et
        for ogrenci in self.ogrenciler:
            bolum = ogrenci.bolum  # Öğrencinin bölümü
            
            # dictionary.get(key, default):
            # - key varsa: değerini döndür
            # - key yoksa: default değeri döndür (0)
            # 
            # Mantık:
            # 1. Bölüm zaten dictionary'de var mı?
            #    - Varsa: Mevcut sayıyı al, 1 ekle
            #    - Yoksa: 0 al, 1 ekle (yani 1 olur)
            # 2. Yeni değeri dictionary'ye kaydet
            
            bolum_dagilimi[bolum] = bolum_dagilimi.get(bolum, 0) + 1
            
            # Örnek çalışma:
            # İlk "Bilgisayar Müh." öğrencisi:
            #   → bolum_dagilimi.get("Bilgisayar Müh.", 0) → 0
            #   → 0 + 1 = 1
            #   → bolum_dagilimi["Bilgisayar Müh."] = 1
            # İkinci "Bilgisayar Müh." öğrencisi:
            #   → bolum_dagilimi.get("Bilgisayar Müh.", 0) → 1
            #   → 1 + 1 = 2
            #   → bolum_dagilimi["Bilgisayar Müh."] = 2
        
        # İSTATİSTİK 3: Kayıt Yılına Göre Dağılım
        # ========================================
        # Hangi yılda kaç öğrenci kayıt oldu?
        # Aynı mantık, bu sefer kayıt yılı için
        
        yil_dagilimi = {}  # Boş dictionary
        
        for ogrenci in self.ogrenciler:
            yil = ogrenci.kayit_yili  # Öğrencinin kayıt yılı
            
            # Aynı mantık: varsa +1, yoksa 0'dan başla
            yil_dagilimi[yil] = yil_dagilimi.get(yil, 0) + 1
        
        # TÜM İSTATİSTİKLERİ BİR DICTIONARY OLARAK DÖNDÜR
        # ================================================
        return {
            'toplam_ogrenci': toplam_ogrenci,      # int: Toplam sayı
            'bolum_dagilimi': bolum_dagilimi,      # dict: Bölüm → Sayı
            'yil_dagilimi': yil_dagilimi           # dict: Yıl → Sayı
        }
