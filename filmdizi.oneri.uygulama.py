# --- SURUM 2: TUM SENARYOLARI KAPSAYAN GELISMIS SURUM ---
import random
import json
import os

DOSYA_ADI = "liste.json"

def verileri_yukle():
    if os.path.exists(DOSYA_ADI):
        with open(DOSYA_ADI, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def verileri_kaydet(icerikler):
    with open(DOSYA_ADI, "w", encoding="utf-8") as f:
        json.dump(icerikler, f, ensure_ascii=False, indent=4)

def menu():
    print("\n--- SINELISTE UYGULAMASI (V2.0) ---")
    print("1. Film/Dizi Ekle")
    print("2. Tum Listeyi Goster")
    print("3. Turune Gore Filtrele (Film/Dizi)")
    print("4. Icerik Puani Guncelle")
    print("5. Icerik Sil")
    print("6. Rastgele Oneri Yap")
    print("7. Cikis")

def ana_program():
    icerikler = verileri_yukle()
    
    while True:
        menu()
        secim = input("Seciminiz (1-7): ").strip()
        
        # 1. VERI EKLEME & KULLANICIDAN VERI ALMA
        if secim == "1":
            ad = input("Film/Dizi Adi: ").strip()
            if not ad:
                print("Hata: Isim bos birakilamaz!")
                continue
                
            tur = input("Turu (Film/Dizi): ").strip().capitalize()
            if tur not in ["Film", "Dizi"]:
                print("Hata: Tur sadece 'Film' veya 'Dizi' olabilir!")
                continue
            
            # HATA KONTROLU
            try:
                puan = float(input("Puani (0-10): "))
                if not (0 <= puan <= 10):
                    print("Hata: Puan 0 ile 10 arasinda olmalidir!")
                    continue
            except ValueError:
                print("Hata: Lutfen gecerli bir sayisal puan giriniz!")
                continue
                
            icerikler.append({"ad": ad, "tur": tur, "puan": puan})
            verileri_kaydet(icerikler)
            print(f"'{ad}' basariyla listeye eklendi ve kaydedildi.")
            
        # 2. VERI LISTELEME
        elif secim == "2":
            if not icerikler:
                print("Listeniz henuz bos. Once bir seyler ekleyin!")
            else:
                print("\n--- TUM LISTENIZ ---")
                for index, i in enumerate(icerikler, 1):
                    print(f"{index}. [{i['tur']}] {i['ad']} - Puan: {i['puan']}/10")
                    
        # 3. ARAMA VEYA FILTRELEME
        elif secim == "3":
            if not icerikler:
                print("Liste bos oldugu icin filtreleme yapilamiyor.")
                continue
            hedef_tur = input("Filtrelenecek turu secin (Film/Dizi): ").strip().capitalize()
            
            print(f"\n--- {hedef_tur.upper()} LISTESI ---")
            bulundu = False
            for index, i in enumerate(icerikler, 1):
                if i['tur'] == hedef_tur:
                    print(f"{index}. {i['ad']} - Puan: {i['puan']}/10")
                    bulundu = True
            if not bulundu:
                print(f"Listede '{hedef_tur}' turunde hicbir icerik bulunamadi.")
                
        # 4. GUNCELLEME
        elif secim == "4":
            if not icerikler:
                print("Guncellenecek icerik yok, liste bos.")
                continue
            ad = input("Puanini guncellemek istediginiz icerigin adi: ").strip()
            bulundu = False
            for i in icerikler:
                if i['ad'].lower() == ad.lower():
                    try:
                        yeni_puan = float(input(f"'{i['ad']}' icin yeni puan (0-10): "))
                        if 0 <= yeni_puan <= 10:
                            i['puan'] = yeni_puan
                            verileri_kaydet(icerikler)
                            print(f"'{i['ad']}' iceriginin puani {yeni_puan} olarak guncellendi.")
                        else:
                            print("Hata: Puan 0-10 arasinda olmalidir.")
                    except ValueError:
                        print("Hata: Gecersiz sayisal deger.")
                    bulundu = True
                    break
            if not bulundu:
                print("Belirtilen isimde bir icerik bulunamadi.")

        # 5. SILME
        elif secim == "5":
            if not icerikler:
                print("Silinecek icerik yok, liste bos.")
                continue
            ad = input("Silmek istediginiz icerigin tam adini yazin: ").strip()
            bulundu = False
            for i in icerikler:
                if i['ad'].lower() == ad.lower():
                    icerikler.remove(i)
                    verileri_kaydet(icerikler)
                    print(f"'{i['ad']}' listeden tamamen silindi.")
                    bulundu = True
                    break
            if not bulundu:
                print("Belirtilen isimde bir icerik bulunamadi.")
                
        # 6. RASTGELE ONERI
        elif secim == "6":
            if not icerikler:
                print("Hata: Oneri yapabilmek icin listenizde en az bir icerik olmali!")
            else:
                oneri = random.choice(icerikler)
                print(f"\nSizin icin sectigimiz icerik: {oneri['ad']} ({oneri['tur']}) - Puan: {oneri['puan']}")
                
        # 7. CIKIS
        elif secim == "7":
            print("Uygulamadan cikiliyor. Iyi seyirler!")
            break
        else:
            print("Gecersiz secim! Lutfen 1-7 arasinda bir rakam girin.")

if __name__ == "__main__":
    ana_program()