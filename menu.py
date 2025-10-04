# =============================================================================
# GEREKLİ MODÜLLER (IMPORTS)
# =============================================================================

import os   # İşletim sistemi komutları (ekran temizleme)
import sys  # Sistem işlemleri (program kapatma vb. - şu an kullanılmıyor)
from ogrenci import Ogrenci  # Kendi yazdığımız Ogrenci sınıfı
from ogrenci_yonetim_sistemi import OgrenciYonetimSistemi  # İş mantığı sınıfı


# =============================================================================
# SINIF: Menu (Kullanıcı Arayüzü Katmanı - UI Layer)
# =============================================================================
# Bu sınıf, kullanıcı ile sistem arasındaki etkileşimi yönetir
# Presentation Layer (Sunum Katmanı) olarak da bilinir
# =============================================================================

class Menu:
    """
    Kullanıcı Menü Sistemi - Arayüz Katmanı
    
    Bu sınıf:
    1. Menüleri ekrana basar
    2. Kullanıcıdan input alır
    3. İş mantığı sınıfını (OgrenciYonetimSistemi) çağırır
    4. Sonuçları kullanıcıya gösterir
    
    Tasarım Prensibi: Separation of Concerns (Endişelerin Ayrılması)
    - Menu sınıfı: Sadece arayüz ile ilgilenir
    - OgrenciYonetimSistemi: Sadece iş mantığı ile ilgilenir
    """
    
    # ==========================================================================
    # CONSTRUCTOR (Yapıcı Metod)
    # ==========================================================================
    
    def __init__(self):
        """
        Menu nesnesini başlatır
        
        İki önemli değişken oluşturur:
        1. self.sistem: İş mantığı sınıfının nesnesi
        2. self.calisir: Program çalışıyor mu? (True/False)
        """
        
        # OgrenciYonetimSistemi sınıfından nesne oluştur
        # Bu nesne, tüm öğrenci işlemlerini yapacak
        # Constructor çağrıldığında otomatik olarak dosyadan veri yükler
        self.sistem = OgrenciYonetimSistemi()
        
        # Bayrak (flag) değişkeni
        # True: Program çalışmaya devam etsin
        # False: Program sonlansın
        # Ana döngü (while) bu değişkene bakacak
        self.calisir = True
    
    # ==========================================================================
    # YARDIMCI METODLAR (Helper Methods)
    # ==========================================================================
    
    def ekrani_temizle(self):
        """
        Konsol ekranını temizler (clear screen)
        
        Neden gerekli?
        - Eski metinleri ekrandan kaldırır
        - Daha temiz ve düzenli bir görünüm sağlar
        - Her menü görüntülendiğinde ekran yenilenir
        
        Çalışma Mantığı:
        - Windows: 'cls' komutu çalıştırılır
        - Linux/Mac: 'clear' komutu çalıştırılır
        """
        
        # os.system(): İşletim sistemine komut gönderir
        
        # os.name: İşletim sistemi türünü döndürür
        # 'nt': Windows (New Technology)
        # 'posix': Linux, Mac, Unix
        
        # Ternary operator (tek satır if-else):
        # degisken = deger1 if kosul else deger2
        # Eğer kosul True ise deger1, False ise deger2 kullanılır
        
        os.system('cls' if os.name == 'nt' else 'clear')
        
        # Açıklaması:
        # - Eğer işletim sistemi Windows ise ('nt')
        #   → 'cls' komutunu çalıştır
        # - Değilse (Linux/Mac)
        #   → 'clear' komutunu çalıştır
    
    def bekle(self):
        """
        Kullanıcının Enter tuşuna basmasını bekler
        
        Neden gerekli?
        - İşlem sonuçlarını okumak için kullanıcıya zaman verir
        - Otomatik devam etmez, kullanıcı kontrolündedir
        - Mesajları okumadan ekran değişmez
        
        Kullanım Yeri:
        - İşlem tamamlandıktan sonra
        - Hata mesajı gösterildikten sonra
        - Listeleme işlemlerinden sonra
        """
        
        # input(): Kullanıcıdan metin girişi bekler
        # Burada dönen değer kullanılmıyor (sadece bekleme amacıyla)
        # Kullanıcı Enter'a basana kadar program durur
        input("\nDevam etmek için Enter tuşuna basın...")
        # \n: Yeni satır (new line) - Üstte bir boşluk bırakır
    
    # ==========================================================================
    # METOD: ana_menu_goster (Ana Menü Görüntüleme)
    # ==========================================================================
    
    def ana_menu_goster(self):
        """
        Ana menüyü ekrana yazdırır
        
        Bu metod:
        1. Ekranı temizler (eski içeriği siler)
        2. Güzel bir başlık kutusu çizer
        3. 9 farklı seçeneği listeler
        
        Kullanılan Karakterler:
        - ╔ ╗ ╚ ╝ : Köşe karakterleri (box drawing)
        - ═ : Yatay çizgi
        - ║ : Dikey çizgi
        - ╠ ╣ : Orta bağlantı noktaları
        
        Not: Bu karakterler UTF-8 encoding gerektirir
        """
        
        # Önce ekranı temizle (önceki menüyü sil)
        self.ekrani_temizle()
        
        # print(): Ekrana metin yazdırır ve sonuna otomatik \n (yeni satır) ekler
        
        # Üst kenar
        print("╔══════════════════════════════════════════════════════════════════════════════╗")
        
        # Başlık
        print("║                          ÖĞRENCİ YÖNETİM SİSTEMİ                           ║")
        
        # Ayırıcı çizgi
        print("╠══════════════════════════════════════════════════════════════════════════════╣")
        
        # Boş satır (estetik)
        print("║                                                                              ║")
        
        # MENÜ SEÇENEKLERİ (1-9)
        # Her satır 80 karakter genişliğinde
        # Metinler manuel olarak hizalanmış
        print("║  1. Öğrenci Ekle                                                             ║")
        print("║  2. Öğrenci Ara                                                              ║")
        print("║  3. Öğrenci Güncelle                                                         ║")
        print("║  4. Öğrenci Sil                                                              ║")
        print("║  5. Tüm Öğrencileri Listele                                                  ║")
        print("║  6. İstatistikler                                                            ║")
        print("║  7. Verileri Kaydet                                                          ║")
        print("║  8. Verileri Yükle                                                           ║")
        print("║  9. Çıkış                                                                    ║")
        
        # Boş satır
        print("║                                                                              ║")
        
        # Alt kenar
        print("╚══════════════════════════════════════════════════════════════════════════════╝")
    
    # ==========================================================================
    # METOD: ogrenci_ekle_menu (Öğrenci Ekleme Arayüzü)
    # ==========================================================================
    # Kullanıcıdan öğrenci bilgilerini alır ve sisteme ekler
    
    def ogrenci_ekle_menu(self):
        """
        Öğrenci ekleme menüsü
        
        İşlem Akışı:
        1. Ekranı temizle ve başlık göster
        2. Kullanıcıdan tüm bilgileri al
        3. Bilgileri doğrula (validation)
        4. Ogrenci nesnesi oluştur
        5. Sisteme ekle
        6. Sonucu göster
        
        Hata Yönetimi:
        - Boş değer kontrolü
        - TC No format kontrolü (11 hane, sadece rakam)
        - Kayıt yılı kontrolü (sayı mı?)
        - Genel hata yakalama (try-except)
        """
        
        # Ekranı temizle
        self.ekrani_temizle()
        
        # Başlık kutusu
        print("╔══════════════════════════════════════════════════════════════════════════════╗")
        print("║                                ÖĞRENCİ EKLE                                 ║")
        print("╚══════════════════════════════════════════════════════════════════════════════╝")
        print()  # Boş satır (okunabilirlik için)
        
        # TRY-EXCEPT BLOĞU: Hata yönetimi
        # ================================
        # Kullanıcı Ctrl+C yapabilir (KeyboardInterrupt)
        # Beklenmeyen hatalar olabilir (Exception)
        try:
            # INPUT 1: Ad Soyad
            # =================
            # input(): Kullanıcıdan metin girişi alır
            # .strip(): Baş ve sondaki boşlukları siler
            #   Örnek: "  Ali Veli  ".strip() → "Ali Veli"
            ad_soyad = input("Ad Soyad: ").strip()
            
            # VALİDASYON: Boş mu kontrol et
            # not ad_soyad: Eğer ad_soyad boş string ise ("" veya sadece boşluklar)
            if not ad_soyad:
                print("❌ Ad Soyad boş olamaz!")  # Hata mesajı
                self.bekle()  # Kullanıcı mesajı okusun
                return  # Metoddan çık (ekleme işlemi iptal)
            
            # INPUT 2: TC Kimlik No
            # =====================
            # TC No: 11 haneli, sadece rakamlardan oluşmalı
            tc_no = input("TC No: ").strip()
            
            # VALİDASYON: Üç kontrol
            # 1. not tc_no: Boş mu?
            # 2. len(tc_no) != 11: Uzunluk 11 değil mi?
            # 3. not tc_no.isdigit(): Sadece rakamlardan oluşmuyor mu?
            #    isdigit(): String'in tamamı rakam mı kontrol eder
            #    "12345" → True, "123a5" → False
            # or operatörü: Bunlardan BİRİ bile True ise if bloğu çalışır
            if not tc_no or len(tc_no) != 11 or not tc_no.isdigit():
                print("❌ TC No 11 haneli sayı olmalıdır!")
                self.bekle()
                return  # İşlemi iptal et
            
            # INPUT 3-9: Diğer Bilgiler
            # =========================
            # Bu alanlar için özel validation yok (isteğe bağlı bilgiler)
            dogum_tarihi = input("Doğum Tarihi (GG/AA/YYYY): ").strip()
            adres = input("Adres: ").strip()
            telefon = input("Telefon: ").strip()
            e_posta = input("E-posta: ").strip()
            bolum = input("Bölüm: ").strip()
            fakulte = input("Fakülte: ").strip()
            program = input("Program (Lisans/Yüksek Lisans/Doktora): ").strip()
            
            # INPUT 10: Kayıt Yılı
            # ====================
            # Sayı olmalı (örnek: 2020, 2021)
            kayit_yili = input("Kayıt Yılı: ").strip()
            
            # VALİDASYON: Sayı mı kontrol et
            if not kayit_yili.isdigit():
                print("❌ Kayıt yılı sayı olmalıdır!")
                self.bekle()
                return
            
            # INPUT 11: Öğrenci Numarası
            # ==========================
            # Benzersiz olmalı, boş olamaz
            ogrenci_no = input("Öğrenci No: ").strip()
            
            # VALİDASYON: Boş mu kontrol et
            if not ogrenci_no:
                print("❌ Öğrenci numarası boş olamaz!")
                self.bekle()
                return
            
            # TÜM BİLGİLER ALINDI VE DOĞRULANDI!
            # ==================================
            
            # YENİ ÖĞRENCİ NESNESİ OLUŞTUR
            # ============================
            # Ogrenci sınıfının constructor'ını çağır
            # Tüm parametreleri sırayla gönder
            yeni_ogrenci = Ogrenci(
                ad_soyad, tc_no, dogum_tarihi, adres, telefon,
                e_posta, bolum, fakulte, program, kayit_yili, ogrenci_no
            )
            
            # SİSTEME EKLE
            # ============
            # self.sistem: OgrenciYonetimSistemi nesnesi
            # .ogrenci_ekle(): İş mantığı metodu
            # Dönen değer: (basari, mesaj) tuple'ı
            basari, mesaj = self.sistem.ogrenci_ekle(yeni_ogrenci)
            
            # SONUCU KULLANICIYA GÖSTER
            # ==========================
            # f-string: {değişken} şeklinde kullanım
            if basari:  # True ise
                print(f"✅ {mesaj}")  # Başarı mesajı (yeşil onay)
            else:  # False ise
                print(f"❌ {mesaj}")  # Hata mesajı (kırmızı X)
            
        # HATA YAKALAMA 1: Ctrl+C (Keyboard Interrupt)
        # =============================================
        except KeyboardInterrupt:
            # Kullanıcı Ctrl+C tuşuna bastı
            print("\n❌ İşlem iptal edildi!")
            
        # HATA YAKALAMA 2: Diğer Tüm Hatalar
        # ===================================
        except Exception as e:
            # Beklenmeyen bir hata oldu
            # e: Hata nesnesini tutar
            print(f"❌ Beklenmeyen hata: {str(e)}")
        
        # Her durumda kullanıcıyı beklet (sonucu okusun)
        self.bekle()
    
    def ogrenci_ara_menu(self):
        """Öğrenci arama menüsü"""
        self.ekrani_temizle()
        print("╔══════════════════════════════════════════════════════════════════════════════╗")
        print("║                                ÖĞRENCİ ARA                                  ║")
        print("╚══════════════════════════════════════════════════════════════════════════════╝")
        print()
        print("1. Öğrenci Numarasına Göre Ara")
        print("2. İsme Göre Ara")
        print("3. Bölüme Göre Ara")
        print("4. Ana Menüye Dön")
        print()
        
        secim = input("Seçiminiz (1-4): ").strip()
        
        if secim == "1":
            ogrenci_no = input("Öğrenci No: ").strip()
            bulunan_ogrenciler = self.sistem.ogrenci_numara_ara(ogrenci_no)
        elif secim == "2":
            isim = input("İsim (kısmi arama desteklenir): ").strip()
            bulunan_ogrenciler = self.sistem.ogrenci_isim_ara(isim)
        elif secim == "3":
            bolum = input("Bölüm (kısmi arama desteklenir): ").strip()
            bulunan_ogrenciler = self.sistem.ogrenci_bolum_ara(bolum)
        elif secim == "4":
            return
        else:
            print("❌ Geçersiz seçim!")
            self.bekle()
            return
        
        # Sonuçları göster
        if bulunan_ogrenciler:
            print(f"\n✅ {len(bulunan_ogrenciler)} öğrenci bulundu:")
            for ogrenci in bulunan_ogrenciler:
                print(ogrenci)
        else:
            print("❌ Hiç öğrenci bulunamadı!")
        
        self.bekle()
    
    def ogrenci_guncelle_menu(self):
        """Öğrenci güncelleme menüsü"""
        self.ekrani_temizle()
        print("╔══════════════════════════════════════════════════════════════════════════════╗")
        print("║                             ÖĞRENCİ GÜNCELLE                               ║")
        print("╚══════════════════════════════════════════════════════════════════════════════╝")
        print()
        
        ogrenci_no = input("Güncellenecek öğrencinin numarası: ").strip()
        
        # Önce öğrenciyi bul ve göster
        bulunan_ogrenciler = self.sistem.ogrenci_numara_ara(ogrenci_no)
        if not bulunan_ogrenciler:
            print("❌ Öğrenci bulunamadı!")
            self.bekle()
            return
        
        mevcut_ogrenci = bulunan_ogrenciler[0]
        print("\nMevcut öğrenci bilgileri:")
        print(mevcut_ogrenci)
        
        print("\nGüncellemek istediğiniz alanları girin (boş bırakırsanız değişmez):")
        
        guncellemeler = {}
        
        yeni_ad_soyad = input(f"Ad Soyad [{mevcut_ogrenci.ad_soyad}]: ").strip()
        if yeni_ad_soyad:
            guncellemeler['ad_soyad'] = yeni_ad_soyad
        
        yeni_tc_no = input(f"TC No [{mevcut_ogrenci.tc_no}]: ").strip()
        if yeni_tc_no:
            if len(yeni_tc_no) != 11 or not yeni_tc_no.isdigit():
                print("❌ TC No 11 haneli sayı olmalıdır!")
                self.bekle()
                return
            guncellemeler['tc_no'] = yeni_tc_no
        
        yeni_dogum_tarihi = input(f"Doğum Tarihi [{mevcut_ogrenci.dogum_tarihi}]: ").strip()
        if yeni_dogum_tarihi:
            guncellemeler['dogum_tarihi'] = yeni_dogum_tarihi
        
        yeni_adres = input(f"Adres [{mevcut_ogrenci.adres}]: ").strip()
        if yeni_adres:
            guncellemeler['adres'] = yeni_adres
        
        yeni_telefon = input(f"Telefon [{mevcut_ogrenci.telefon}]: ").strip()
        if yeni_telefon:
            guncellemeler['telefon'] = yeni_telefon
        
        yeni_e_posta = input(f"E-posta [{mevcut_ogrenci.e_posta}]: ").strip()
        if yeni_e_posta:
            guncellemeler['e_posta'] = yeni_e_posta
        
        yeni_bolum = input(f"Bölüm [{mevcut_ogrenci.bolum}]: ").strip()
        if yeni_bolum:
            guncellemeler['bolum'] = yeni_bolum
        
        yeni_fakulte = input(f"Fakülte [{mevcut_ogrenci.fakulte}]: ").strip()
        if yeni_fakulte:
            guncellemeler['fakulte'] = yeni_fakulte
        
        yeni_program = input(f"Program [{mevcut_ogrenci.program}]: ").strip()
        if yeni_program:
            guncellemeler['program'] = yeni_program
        
        yeni_kayit_yili = input(f"Kayıt Yılı [{mevcut_ogrenci.kayit_yili}]: ").strip()
        if yeni_kayit_yili:
            if not yeni_kayit_yili.isdigit():
                print("❌ Kayıt yılı sayı olmalıdır!")
                self.bekle()
                return
            guncellemeler['kayit_yili'] = yeni_kayit_yili
        
        if guncellemeler:
            basari, mesaj = self.sistem.ogrenci_guncelle(ogrenci_no, **guncellemeler)
            if basari:
                print(f"✅ {mesaj}")
            else:
                print(f"❌ {mesaj}")
        else:
            print("ℹ️ Hiçbir alan güncellenmedi.")
        
        self.bekle()
    
    def ogrenci_sil_menu(self):
        """Öğrenci silme menüsü"""
        self.ekrani_temizle()
        print("╔══════════════════════════════════════════════════════════════════════════════╗")
        print("║                               ÖĞRENCİ SİL                                   ║")
        print("╚══════════════════════════════════════════════════════════════════════════════╝")
        print()
        
        ogrenci_no = input("Silinecek öğrencinin numarası: ").strip()
        
        # Önce öğrenciyi bul ve göster
        bulunan_ogrenciler = self.sistem.ogrenci_numara_ara(ogrenci_no)
        if not bulunan_ogrenciler:
            print("❌ Öğrenci bulunamadı!")
            self.bekle()
            return
        
        mevcut_ogrenci = bulunan_ogrenciler[0]
        print("\nSilinecek öğrenci:")
        print(mevcut_ogrenci)
        
        onay = input("\n⚠️  Bu öğrenciyi silmek istediğinizden emin misiniz? (E/H): ").strip().upper()
        
        if onay == 'E':
            basari, mesaj = self.sistem.ogrenci_sil(ogrenci_no)
            if basari:
                print(f"✅ {mesaj}")
            else:
                print(f"❌ {mesaj}")
        else:
            print("ℹ️ Silme işlemi iptal edildi.")
        
        self.bekle()
    
    def tum_ogrencileri_listele_menu(self):
        """Tüm öğrencileri listeleme menüsü"""
        self.ekrani_temizle()
        print("╔══════════════════════════════════════════════════════════════════════════════╗")
        print("║                         TÜM ÖĞRENCİLERİ LİSTELE                            ║")
        print("╚══════════════════════════════════════════════════════════════════════════════╝")
        print()
        
        ogrenciler = self.sistem.tum_ogrencileri_listele()
        
        if ogrenciler:
            print(f"Toplam {len(ogrenciler)} öğrenci kayıtlı:\n")
            for i, ogrenci in enumerate(ogrenciler, 1):
                print(f"--- {i}. ÖĞRENCİ ---")
                print(ogrenci)
                
                # Her 3 öğrenciden sonra bekle
                if i % 3 == 0 and i < len(ogrenciler):
                    devam = input("Devam etmek için Enter, çıkmak için 'q' yazın: ").strip()
                    if devam.lower() == 'q':
                        break
        else:
            print("❌ Hiç öğrenci kaydı bulunmuyor!")
        
        self.bekle()
    
    def istatistikler_menu(self):
        """İstatistikler menüsü"""
        self.ekrani_temizle()
        print("╔══════════════════════════════════════════════════════════════════════════════╗")
        print("║                              İSTATİSTİKLER                                  ║")
        print("╚══════════════════════════════════════════════════════════════════════════════╝")
        print()
        
        stats = self.sistem.istatistikler()
        
        print(f"📊 Toplam Öğrenci Sayısı: {stats['toplam_ogrenci']}")
        print()
        
        if stats['bolum_dagilimi']:
            print("📈 Bölümlere Göre Dağılım:")
            for bolum, sayi in sorted(stats['bolum_dagilimi'].items()):
                print(f"   • {bolum}: {sayi} öğrenci")
            print()
        
        if stats['yil_dagilimi']:
            print("📅 Kayıt Yılına Göre Dağılım:")
            for yil, sayi in sorted(stats['yil_dagilimi'].items()):
                print(f"   • {yil}: {sayi} öğrenci")
        
        self.bekle()
    
    def verileri_kaydet_menu(self):
        """Verileri kaydetme menüsü"""
        self.ekrani_temizle()
        print("╔══════════════════════════════════════════════════════════════════════════════╗")
        print("║                            VERİLERİ KAYDET                                  ║")
        print("╚══════════════════════════════════════════════════════════════════════════════╝")
        print()
        
        basari, mesaj = self.sistem.dosyaya_kaydet()
        
        if basari:
            print(f"✅ {mesaj}")
        else:
            print(f"❌ {mesaj}")
        
        self.bekle()
    
    def verileri_yukle_menu(self):
        """Verileri yükleme menüsü"""
        self.ekrani_temizle()
        print("╔══════════════════════════════════════════════════════════════════════════════╗")
        print("║                             VERİLERİ YÜKLE                                  ║")
        print("╚══════════════════════════════════════════════════════════════════════════════╝")
        print()
        
        onay = input("⚠️  Mevcut veriler kaybolacak! Devam etmek istiyor musunuz? (E/H): ").strip().upper()
        
        if onay == 'E':
            basari, mesaj = self.sistem.dosyadan_yukle()
            
            if basari:
                print(f"✅ {mesaj}")
            else:
                print(f"❌ {mesaj}")
        else:
            print("ℹ️ Yükleme işlemi iptal edildi.")
        
        self.bekle()
    
    # ==========================================================================
    # METOD: calistir (ANA PROGRAM DÖNGÜSÜ) ⭐⭐⭐
    # ==========================================================================
    # PROGRAMIN KALBİ! Bu metod sürekli çalışır ve kullanıcı ile etkileşir
    
    def calistir(self):
        """
        Ana program döngüsü (Main Loop)
        
        Bu metod:
        1. Menüyü gösterir
        2. Kullanıcı seçimini alır
        3. İlgili metodu çağırır
        4. Tekrar başa döner (sonsuz döngü)
        5. Kullanıcı çıkış yapana kadar devam eder
        
        Döngü Tipi: SONSUZ DÖNGÜ (Infinite Loop)
        - while self.calisir: → self.calisir True olduğu sürece döner
        - Çıkış: self.calisir = False yapılırsa durur
        """
        
        # WHILE DÖNGÜSÜ: Koşul True olduğu sürece tekrarlar
        # ==================================================
        # while koşul:
        #     kod bloğu
        #     (koşul True olduğu sürece çalışır)
        
        while self.calisir:  # self.calisir True olduğu sürece
            # TRY-EXCEPT: Her döngü başında hata kontrolü
            try:
                # 1. ADIM: Menüyü Göster
                # =======================
                # Ana menüyü ekrana yazdır
                self.ana_menu_goster()
                
                # 2. ADIM: Kullanıcı Seçimini Al
                # ===============================
                # input(): Kullanıcıdan giriş bekler
                # .strip(): Boşlukları temizler
                secim = input("\nSeçiminizi yapın (1-9): ").strip()
                
                # 3. ADIM: Seçime Göre İşlem Yap
                # ===============================
                # if-elif-else ZİNCİRİ: Çoklu koşul kontrolü
                # elif: "else if" kısaltması (değilse eğer)
                
                if secim == "1":  # Eğer kullanıcı "1" girdiyse
                    self.ogrenci_ekle_menu()  # Öğrenci ekleme metodunu çağır
                    
                elif secim == "2":  # Değilse eğer "2" girdiyse
                    self.ogrenci_ara_menu()  # Arama metodunu çağır
                    
                elif secim == "3":
                    self.ogrenci_guncelle_menu()  # Güncelleme metodu
                    
                elif secim == "4":
                    self.ogrenci_sil_menu()  # Silme metodu
                    
                elif secim == "5":
                    self.tum_ogrencileri_listele_menu()  # Listeleme metodu
                    
                elif secim == "6":
                    self.istatistikler_menu()  # İstatistik metodu
                    
                elif secim == "7":
                    self.verileri_kaydet_menu()  # Kaydetme metodu
                    
                elif secim == "8":
                    self.verileri_yukle_menu()  # Yükleme metodu
                    
                elif secim == "9":  # Çıkış seçeneği
                    self.cikis()  # Çıkış metodunu çağır
                    # Bu metod self.calisir = False yapar
                    # Böylece while döngüsü sonlanır
                    
                else:  # Hiçbiri değilse (geçersiz giriş)
                    print("❌ Geçersiz seçim! Lütfen 1-9 arası bir sayı girin.")
                    self.bekle()  # Kullanıcı mesajı okusun
                
                # 4. ADIM: Döngü Başa Döner
                # ==========================
                # while döngüsünün sonuna gelindi
                # Tekrar başa dön (menüyü göster)
            
            # HATA YAKALAMA 1: Ctrl+C (Kullanıcı programı zorla kapattı)
            # ===========================================================
            except KeyboardInterrupt:
                print("\n\n⚠️  Program kapatılıyor...")
                self.cikis()  # Düzgün bir şekilde çık (verilenri kaydet)
                
            # HATA YAKALAMA 2: Beklenmeyen Hatalar
            # =====================================
            except Exception as e:
                # Herhangi bir hata oldu ama program çökmemeli
                # Hatayı göster ve devam et
                print(f"\n❌ Beklenmeyen hata: {str(e)}")
                self.bekle()
                # Döngü devam eder, menü tekrar gösterilir
    
    # ==========================================================================
    # METOD: cikis (Program Sonlandırma)
    # ==========================================================================
    # Programı düzgün bir şekilde kapatır
    
    def cikis(self):
        """
        Programdan güvenli çıkış yapar
        
        İşlem Adımları:
        1. Ekranı temizle
        2. Veda mesajı göster
        3. Verileri otomatik kaydet (data loss önleme)
        4. Döngüyü sonlandır (self.calisir = False)
        
        Bu metod neden önemli?
        - Veriler kaybolmaz (otomatik kayıt)
        - Kullanıcı bilgilendirilir
        - Program düzgün kapanır (crash değil)
        """
        
        # Ekranı temizle (temiz bir kapanış görünümü)
        self.ekrani_temizle()
        
        # Başlık kutusu
        print("╔══════════════════════════════════════════════════════════════════════════════╗")
        print("║                          PROGRAM KAPATILIYOR                                ║")
        print("╚══════════════════════════════════════════════════════════════════════════════╝")
        print()  # Boş satır
        
        # KRİTİK: Otomatik Kaydetme
        # ==========================
        # Kullanıcı kaydetmeyi unutmuş olabilir!
        # Çıkışta otomatik kaydet, veri kaybını önle
        
        print("📁 Veriler otomatik olarak kaydediliyor...")
        
        # İş mantığı sınıfını çağır, dosyaya kaydet
        basari, mesaj = self.sistem.dosyaya_kaydet()
        
        # Sonucu kullanıcıya bildir
        if basari:  # Kaydetme başarılı
            print(f"✅ {mesaj}")
        else:  # Kaydetme başarısız (disk dolu, izin yok vs.)
            print(f"⚠️  {mesaj}")  # Uyarı göster ama yine de çık
        
        # Veda mesajı
        print("\n👋 Öğrenci Yönetim Sistemi kapatıldı. İyi günler!")
        
        # EN ÖNEMLİ SATIR: Döngüyü sonlandır
        # ===================================
        # self.calisir = False yaparak while döngüsünü durduruyoruz
        # while self.calisir: → False olunca döngü biter
        # Program sona erer
        self.calisir = False
