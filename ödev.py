# Sihirli Kare Oluşturma Programı

def sihirli_kare_olustur(n):
    """n x n boyutunda sihirli kare oluşturur"""
    # n x n boyutunda sıfırlardan oluşan kare oluştur
    kare = [[0] * n for _ in range(n)]
    
    # Başlangıç: ilk satır, orta sütun
    satir = 0
    sutun = n // 2
    
    # 1'den n^2'ye kadar sayıları yerleştir
    for sayi in range(1, n * n + 1):
        # Mevcut hücreye sayıyı yerleştir
        kare[satir][sutun] = sayi
        
        # Sonraki pozisyon: bir yukarı, bir sola (küre mantığı ile)
        yeni_satir = (satir - 1) % n
        yeni_sutun = (sutun - 1) % n
        
        # Eğer hücre doluysa, mevcut pozisyonun bir altına git
        if kare[yeni_satir][yeni_sutun] != 0:
            yeni_satir = (satir + 1) % n
            yeni_sutun = sutun
        
        satir = yeni_satir
        sutun = yeni_sutun
    
    return kare


def kare_yazdir(kare):
    """Kareyi ekrana yazdır"""
    n = len(kare)
    # En geniş sayının kaç basamak olduğunu bul
    genislik = len(str(n * n))
    
    # Her satırı yazdır
    for satir in kare:
        for sayi in satir:
            print(f"{sayi:>{genislik}}", end="  ")
        print()


def toplam_goster(kare):
    """Satır, sütun ve köşegen toplamlarını göster"""
    n = len(kare)
    sihirli_toplam = n * (n * n + 1) // 2
    
    print(f"\nSihirli Toplam: {sihirli_toplam}")
    print("-" * 40)
    
    # Satır toplamları
    print("Satır Toplamları:")
    for i in range(n):
        toplam = sum(kare[i])
        print(f"  Satır {i+1}: {toplam}")
    
    # Sütun toplamları
    print("\nSütun Toplamları:")
    for j in range(n):
        toplam = sum(kare[i][j] for i in range(n))
        print(f"  Sütun {j+1}: {toplam}")
    
    # Köşegen toplamları
    ana_kosegen = sum(kare[i][i] for i in range(n))
    yan_kosegen = sum(kare[i][n-1-i] for i in range(n))
    
    print("\nKöşegen Toplamları:")
    print(f"  Ana köşegen: {ana_kosegen}")
    print(f"  Yan köşegen: {yan_kosegen}")

if __name__ == "__main__":
    n = int(input("Karenin boyutunu girin (tek sayı): "))
    kare = sihirli_kare_olustur(n)
    kare_yazdir(kare)
    toplam_goster(kare)
