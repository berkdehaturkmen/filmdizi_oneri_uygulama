# --- SURUM 1: ILK TASLAK (HATALI VE EKSIK VERSIYON) ---
import random

# Veriler sadece RAM'de tutuluyor (Program kapaninca silinir)
icerikler = []

def menu():
    print("\n--- SINELISTE UYGULAMASI (V1) ---")
    print("1. Film/Dizi Ekle")
    print("2. Listeyi Goster")
    print("3. Rastgele Oneri Yap")
    print("4. Sil")
    print("5. Cikis")

while True:
    menu()
    secim = input("Seciminiz: ")
    
    if secim == "1":
        ad = input("Isim: ")
        tur = input("Tur (Film/Dizi): ")
        # HATA RISKI: Kullanici sayi yerine harf girerse program coker (ValueError)
        puan = float(input("Puan (0-10): ")) 
        icerikler.append({"ad": ad, "tur": tur, "puan": puan})
        print("Eklendi.")

    elif secim == "2":
        # EKSIKLIK: Liste bossa kullaniciya bilgi vermiyor, bos ekran kaliyor.
        for i in icerikler:
            print(f"{i['ad']} - {i['tur']} - Puan: {i['puan']}")

    elif secim == "3":
        # KRITIK HATA: Eger liste bossa random.choice programi tamamen kapatir (IndexError)
        oneri = random.choice(icerikler) 
        print(f"Onerilen: {oneri['ad']}")

    elif secim == "4":
        ad = input("Silinecek icerik adi: ")
        # EKSIKLIK: Sadece ilk buldugunu siler ve liste bossa kontrol yapmaz.
        for i in icerikler:
            if i['ad'] == ad:
                icerikler.remove(i)
                print("Silindi.")

    elif secim == "5":
        print("Cikiliyor...")
        break