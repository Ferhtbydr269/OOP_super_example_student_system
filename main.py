#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# =============================================================================
# Shebang satırı: Linux/Mac'te bu dosyayı direkt çalıştırabilmeyi sağlar
# Encoding bildirimi: Türkçe karakterlerin doğru görünmesi için UTF-8 kullan
# =============================================================================

"""
===============================================================================
                        ÖĞRENCİ YÖNETİM SİSTEMİ
===============================================================================

Bu program, üniversite öğrencilerinin bilgilerini yönetmek için 
geliştirilmiş kapsamlı bir masaüstü uygulamasıdır.

✨ ÖZELLİKLER:
    1. Öğrenci Ekleme         - Yeni öğrenci kayıtları oluşturma
    2. Öğrenci Arama          - Numara, isim veya bölüme göre filtreleme
    3. Öğrenci Güncelleme     - Mevcut kayıtları düzenleme
    4. Öğrenci Silme          - İstenmeyen kayıtları kaldırma
    5. Listeleme              - Tüm öğrencileri görüntüleme
    6. İstatistikler          - Bölüm ve yıl bazlı analizler
    7. Veri Saklama           - JSON formatında otomatik kaydetme

📋 KULLANIM:
    Terminal veya Command Prompt'ta:
    $ python main.py
    
    veya çift tıklayarak çalıştırın (Windows'ta)

🔧 GEREKSİNİMLER:
    - Python 3.6 veya üstü
    - json modülü (Python ile birlikte gelir)
    - os modülü (Python ile birlikte gelir)

📁 DOSYA YAPISI:
    main.py                      → Program başlatıcı (bu dosya)
    ogrenci.py                   → Öğrenci sınıfı tanımı
    ogrenci_yonetim_sistemi.py   → İş mantığı ve veri yönetimi
    menu.py                      → Kullanıcı arayüzü
    ogrenciler.json              → Veri dosyası (otomatik oluşur)

👨‍💻 Yazar: AI Assistant
📅 Tarih: 2025
===============================================================================
"""

# =============================================================================
# MODÜL İÇE AKTARMA (IMPORT)
# =============================================================================
# menu.py dosyasındaki Menu sınıfını içe aktarıyoruz
# Menu sınıfı, kullanıcı arayüzünü ve etkileşimi yönetir

from menu import Menu


# =============================================================================
# ANA FONKSİYON: main()
# =============================================================================
# Program başladığında çalışacak ana fonksiyon
# Tüm program mantığı burada başlar

def main():
    """
    Programın ana giriş noktası
    
    Bu fonksiyon:
    1. Menü sistemini başlatır
    2. Hata durumlarını yakalar (try-except)
    3. Kullanıcıya bilgi mesajları gösterir
    
    Hata Yönetimi:
        - ImportError: Modül bulunamazsa (dosya eksikse)
        - Exception: Beklenmeyen tüm hatalar
    """
    
    # TRY-EXCEPT BLOĞU: Hata yakalama mekanizması
    # ============================================
    # try: İçindeki kodları çalıştırmayı dener
    # except: Hata olursa çalışır
    
    try:
        # Kullanıcıya hoş geldin mesajı
        print("🎓 Öğrenci Yönetim Sistemi başlatılıyor...")
        
        # Menu sınıfından yeni bir nesne oluştur
        # Menu() → Constructor çağrısı, yeni menu nesnesi yaratır
        menu = Menu()
        
        # menu nesnesinin calistir() metodunu çağır
        # Bu metod, ana program döngüsünü başlatır (sonsuz döngü)
        # Kullanıcı çıkış yapana kadar çalışır
        menu.calistir()
        
    # HATA YAKALAMA 1: ImportError
    # =============================
    # Menu sınıfı bulunamazsa (menu.py dosyası yoksa)
    except ImportError as e:
        # e: hata nesnesini tutar, str(e) ile hata mesajını alırız
        print(f"❌ Modül yükleme hatası: {str(e)}")
        print("Lütfen tüm dosyaların aynı klasörde olduğundan emin olun.")
        
        # Kullanıcı Enter'a basana kadar bekle
        # Böylece hata mesajını okuyabilir
        input("Çıkmak için Enter tuşuna basın...")
    
    # HATA YAKALAMA 2: Genel Exception
    # =================================
    # Yukarıda yakalanmayan tüm diğer hatalar
    except Exception as e:
        print(f"❌ Beklenmeyen hata: {str(e)}")
        print("Program beklenmedik bir hatayla karşılaştı.")
        input("Çıkmak için Enter tuşuna basın...")


# =============================================================================
# PROGRAM GİRİŞ NOKTASI
# =============================================================================
# if __name__ == "__main__":
# Bu satır, dosyanın doğrudan çalıştırılıp çalıştırılmadığını kontrol eder
#
# İki durum var:
# 1. Durum: python main.py ile çalıştırıldığında
#    → __name__ değişkeni "__main__" olur
#    → main() fonksiyonu çalışır
#
# 2. Durum: Başka bir dosyada "import main" yapıldığında
#    → __name__ değişkeni "main" olur
#    → main() fonksiyonu ÇALIŞMAZ
#
# Bu yapı, modüler programlama için önemlidir

if __name__ == "__main__":
    main()  # Ana fonksiyonu çağır ve programı başlat
