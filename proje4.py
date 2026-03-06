def mesafe_hesapla(x1, y1, x2, y2):
    mesafe = abs(x1 - x2) + abs(y1 - y2)
    return mesafe
def batarya_tuketimi(uzaklik, ruzgar_direnci = 1):
    harcanan = uzaklik * ruzgar_direnci
    return harcanan
def toplu_erzak_birak(*bolgeler):
    for bolge in bolgeler:
        print(f"- {bolge} koordinatına yardım kiti bırakıldı")
    return len(bolgeler)
    
dron_x = 0
dron_y = 0
batarya = 100
tespit_edilen_x_listesi = []
tespit_edilen_y_listesi = []
kurtarilan_kisi_sayisi = 0

for i in range(1,16,1):
    print(f"Zaman: {i} | Batarya: {batarya} | Konum: (X: {dron_x}, Y: {dron_y}) | Kurtarılan: {kurtarilan_kisi_sayisi}")
    if batarya <= 0:
        print("HATA: Batarya Sıfır ---- Dron Düştü!")
        break
    secim = int(input("1- Termal Tarama\n2- Uç ve Kurtar\n3- Toplu Erzak Bırakma\n4- Merkez Üsse Dön\n5- Görevi İptal Et"))
    match secim:
        case 1:
            xtespit = int(input("Tespit Edilen Isı İmzasının X Koordinatını Girin: "))
            tespit_edilen_x_listesi.append(xtespit)
            ytespit = int(input("Tespit Edilen Isı İmzasının X Koordinatını Girin: "))
            tespit_edilen_y_listesi.append(ytespit)
            print("Yeni Enkaz Bölgesi Sisteme Kaydedildi.")
        case 2:
            if len(tespit_edilen_x_listesi == 0) or len(tespit_edilen_x_listesi == 0):
                print("HATA: Kayıtlı Hedef Yok!")
            else:
                 sonx = tespit_edilen_x_listesi[-1]
                 sony = tespit_edilen_y_listesi[-1]
                 tuketilen = batarya_tuketimi(mesafe_hesapla(sonx, sony,dron_x,dron_y))
                 if tuketilen <= batarya:
                     batarya -= tuketilen
                     dron_x = sonx
                     dron_y = sony
                     tespit_edilen_x_listesi.remove(sonx)
                     tespit_edilen_y_listesi.remove(sony) #.pop() ta siler
                     kurtarilan_kisi_sayisi += 1
                     print("Hedefe Ulaşıldı, Kurtarma Başarılı!")
                 elif batarya < tuketilen:
                     print("Batarya Yetersiz, Uçuz Yapılamadı!")
        case 3:
            b1 = input("1. Bölge Adını Girin: ")
            b2 = input("2. Bölge Adını Girin: ")
            b3 = input("3. Bölge Adını Girin: ")
            sayi = toplu_erzak_birak(b1, b2, b3)
            print(f"Toplam {sayi} Bölgeye Erzak Bırakıldı.")
        case 4:
            tukenecek = batarya_tuketimi(mesafe_hesapla(dron_x,dron_y,0,0))
            if tukenecek <= batarya:
                batarya -= tukenecek
                dron_x = 0
                dron_y = 0
                batarya = 100
                print("Şarj Tamamlandı.")
            else:
                print("HATA: Batarya Yetersiz!")
        case 5:
            print("Program Sonlandırılıyor...")
            break