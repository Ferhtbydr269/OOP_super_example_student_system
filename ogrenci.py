# ============================================================================
# SINIF TANIMI: Ogrenci
# ============================================================================
# Bu sınıf, bir öğrencinin tüm bilgilerini bir arada tutmak için kullanılır.
# Object-Oriented Programming (OOP) mantığıyla çalışır.
# Her öğrenci için ayrı bir "nesne" (object) oluşturulur.
# ============================================================================

class Ogrenci:
    """Öğrenci bilgilerini tutan sınıf - Blueprint (Taslak) görevi görür"""
    
    # CONSTRUCTOR (Yapıcı Metod) - __init__
    # ====================================
    # Bir öğrenci nesnesi oluşturulduğunda otomatik olarak çalışır
    # Örnek: yeni_ogrenci = Ogrenci("Ali Veli", "12345678901", ...)
    # Bu metod çağrıldığında aşağıdaki parametreleri alır ve nesneye atar
    
    def __init__(self, ad_soyad, tc_no, dogum_tarihi, adres, telefon, e_posta, 
                 bolum, fakulte, program, kayit_yili, ogrenci_no):
        """
        Öğrenci nesnesini başlatır (initialize eder)
        
        Parametreler:
            ad_soyad (str): Öğrencinin adı ve soyadı
            tc_no (str): 11 haneli TC kimlik numarası
            dogum_tarihi (str): Doğum tarihi (GG/AA/YYYY formatında)
            adres (str): Ev adresi
            telefon (str): İletişim telefonu
            e_posta (str): E-posta adresi
            bolum (str): Kayıtlı olduğu bölüm
            fakulte (str): Kayıtlı olduğu fakülte
            program (str): Lisans/Yüksek Lisans/Doktora
            kayit_yili (str): Üniversiteye kayıt yılı
            ogrenci_no (str): Benzersiz öğrenci numarası
        """
        
        # self: Bu nesnenin kendisini temsil eder
        # self.ad_soyad: Bu öğrenci nesnesinin "ad_soyad" özelliği (attribute)
        # = ad_soyad: Fonksiyona gelen parametre değerini ata
        
        self.ad_soyad = ad_soyad              # Öğrencinin adı soyadı
        self.tc_no = tc_no                    # TC kimlik numarası (unique olmalı)
        self.dogum_tarihi = dogum_tarihi      # Doğum tarihi bilgisi
        self.adres = adres                    # İkamet adresi
        self.telefon = telefon                # Telefon numarası
        self.e_posta = e_posta                # E-posta adresi
        self.bolum = bolum                    # Öğrenim gördüğü bölüm
        self.fakulte = fakulte                # Bağlı olduğu fakülte
        self.program = program                # Lisans/YL/Doktora bilgisi
        self.kayit_yili = kayit_yili          # Hangi yıl kaydolduğu
        self.ogrenci_no = ogrenci_no          # Benzersiz öğrenci numarası (unique)
    
    # ÖZEL METOD: __str__
    # ==================
    # Python'da özel (magic/dunder) metodlardan biridir
    # print(ogrenci) veya str(ogrenci) yapıldığında otomatik çalışır
    # Bu metod, öğrenci bilgilerini güzel bir formatta ekrana yazdırır
    
    def __str__(self):
        """
        Öğrenci nesnesini string (metin) olarak döndürür
        
        Kullanımı:
            ogrenci = Ogrenci("Ali Veli", ...)
            print(ogrenci)  # __str__ metodu otomatik çalışır
        
        Return:
            str: Formatlanmış öğrenci bilgileri
        """
        # f-string (formatted string) kullanarak güzel bir tablo oluşturur
        # {self.ad_soyad:<58}: Değeri sol tarafa hizala, 58 karakter genişliğinde
        # < işareti: sol hizalama
        # 58: toplam karakter sayısı (boşluk ekler)
        
        return f"""
╔══════════════════════════════════════════════════════════════════════════════╗
║                              ÖĞRENCİ BİLGİLERİ                              ║
╠══════════════════════════════════════════════════════════════════════════════╣
║ Ad Soyad      : {self.ad_soyad:<58} ║
║ TC No         : {self.tc_no:<58} ║
║ Doğum Tarihi  : {self.dogum_tarihi:<58} ║
║ Adres         : {self.adres:<58} ║
║ Telefon       : {self.telefon:<58} ║
║ E-posta       : {self.e_posta:<58} ║
║ Bölüm         : {self.bolum:<58} ║
║ Fakülte       : {self.fakulte:<58} ║
║ Program       : {self.program:<58} ║
║ Kayıt Yılı    : {self.kayit_yili:<58} ║
║ Öğrenci No    : {self.ogrenci_no:<58} ║
╚══════════════════════════════════════════════════════════════════════════════╝
        """
    
    # METOD: to_dict (Object → Dictionary)
    # ====================================
    # Öğrenci nesnesini sözlük (dictionary) formatına çevirir
    # Bu, verileri JSON dosyasına kaydetmek için gereklidir
    # Çünkü JSON, Python nesnelerini değil sadece temel veri tiplerini destekler
    
    def to_dict(self):
        """
        Öğrenci nesnesini dictionary (sözlük) formatına dönüştürür
        
        Neden gerekli?
        - JSON dosyasına kaydetmek için
        - Veritabanına kaydetmek için
        - API'lere göndermek için
        
        Return:
            dict: Öğrenci bilgilerini içeren sözlük
            
        Örnek:
            ogrenci = Ogrenci("Ali Veli", ...)
            ogrenci_dict = ogrenci.to_dict()
            # {'ad_soyad': 'Ali Veli', 'tc_no': '12345678901', ...}
        """
        # Dictionary (sözlük) oluştur: key-value (anahtar-değer) çiftleri
        # 'ad_soyad': Anahtar (key) - string
        # self.ad_soyad: Değer (value) - nesnenin özelliğinden alınır
        
        return {
            'ad_soyad': self.ad_soyad,              # Ad soyad bilgisi
            'tc_no': self.tc_no,                    # TC kimlik no
            'dogum_tarihi': self.dogum_tarihi,      # Doğum tarihi
            'adres': self.adres,                    # Adres bilgisi
            'telefon': self.telefon,                # Telefon numarası
            'e_posta': self.e_posta,                # E-posta adresi
            'bolum': self.bolum,                    # Bölüm bilgisi
            'fakulte': self.fakulte,                # Fakülte bilgisi
            'program': self.program,                # Program türü
            'kayit_yili': self.kayit_yili,          # Kayıt yılı
            'ogrenci_no': self.ogrenci_no           # Öğrenci numarası
        }
    
    # CLASS METHOD (SINIF METODU): from_dict (Dictionary → Object)
    # ============================================================
    # @classmethod decorator'ü: Bu metodun sınıf metodu olduğunu belirtir
    # Normal metodlar "self" alır (nesne üzerinde çalışır)
    # Class metodlar "cls" alır (sınıf üzerinde çalışır)
    # Bu metod, nesne oluşturmadan önce çağrılabilir
    
    @classmethod  # Decorator: Bu metodun özelliğini değiştirir
    def from_dict(cls, data):
        """
        Dictionary (sözlük) verisinden yeni Ogrenci nesnesi oluşturur
        
        Bu metod to_dict() metodunun tersidir:
        - to_dict(): Object → Dictionary
        - from_dict(): Dictionary → Object
        
        Neden classmethod?
        - Çünkü henüz bir nesne yok, nesneyi bu metod oluşturuyor
        - cls parametresi sınıfın kendisini temsil eder (Ogrenci)
        
        Parametreler:
            cls: Sınıfın kendisi (Ogrenci) - otomatik geçilir
            data (dict): Öğrenci bilgilerini içeren sözlük
        
        Return:
            Ogrenci: Yeni oluşturulmuş öğrenci nesnesi
            
        Kullanım:
            data = {'ad_soyad': 'Ali Veli', 'tc_no': '12345678901', ...}
            ogrenci = Ogrenci.from_dict(data)  # Yeni nesne oluşturuldu
        """
        # cls(...): Sınıfın constructor'ını çağırır (yeni nesne oluşturur)
        # cls, Ogrenci sınıfının kendisidir
        # data['ad_soyad']: Dictionary'den anahtar ile değer çekme
        # data dictionary'sinden her bir bilgiyi çıkarıp constructor'a gönderir
        
        return cls(
            data['ad_soyad'],        # Dictionary'den 'ad_soyad' anahtarının değeri
            data['tc_no'],           # Dictionary'den 'tc_no' anahtarının değeri
            data['dogum_tarihi'],    # Dictionary'den 'dogum_tarihi' anahtarının değeri
            data['adres'],           # Dictionary'den 'adres' anahtarının değeri
            data['telefon'],         # Dictionary'den 'telefon' anahtarının değeri
            data['e_posta'],         # Dictionary'den 'e_posta' anahtarının değeri
            data['bolum'],           # Dictionary'den 'bolum' anahtarının değeri
            data['fakulte'],         # Dictionary'den 'fakulte' anahtarının değeri
            data['program'],         # Dictionary'den 'program' anahtarının değeri
            data['kayit_yili'],      # Dictionary'den 'kayit_yili' anahtarının değeri
            data['ogrenci_no']       # Dictionary'den 'ogrenci_no' anahtarının değeri
        )  # Bu satır yeni bir Ogrenci nesnesi döndürür
