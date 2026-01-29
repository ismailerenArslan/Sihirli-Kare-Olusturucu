# Sihirli Kare Oluşturucu

Bu program, verilen boyutta sihirli kare (magic square) oluşturan bir Python uygulamasıdır.

## Sihirli Kare Nedir?

Sihirli kare, n×n boyutunda bir kare matris olup, 1'den n² sayısına kadar olan ardışık sayıları içerir. Bu karenin özel özelliği, her satır, her sütun ve her iki köşegenin toplamının aynı değere (sihirli toplam) eşit olmasıdır.

### Sihirli Toplam Formülü
```
Sihirli Toplam = n × (n² + 1) / 2
```

## Özellikler

- **Tek boyutlu sihirli kare oluşturma**: 3×3, 5×5, 7×7 gibi tek sayılı boyutlarda sihirli kare üretir
- **Siamese Yöntemi**: Klasik ve etkili bir algoritma kullanır
- **Doğrulama**: Tüm satır, sütun ve köşegen toplamlarını gösterir
- **Düzenli çıktı**: Sayıları hizalı ve okunabilir şekilde görüntüler

## Kurulum

Python 3.6 veya üzeri gereklidir. Ek kütüphane gerektirmez.

```bash
# Dosyayı indirin
git clone [repository-url]

# veya doğrudan çalıştırın
python ödev.py
```

## Kullanım

Programı çalıştırmak için:

```bash
python ödev.py
```

Program sizden bir boyut girmenizi isteyecektir. **Tek sayı** girmelisiniz (örn: 3, 5, 7, 9).

### Örnek Çalıştırma

```
Karenin boyutunu girin (tek sayı): 3
```

**Çıktı:**
```
8  1  6  
3  5  7  
4  9  2  

Sihirli Toplam: 15
----------------------------------------
Satır Toplamları:
  Satır 1: 15
  Satır 2: 15
  Satır 3: 15

Sütun Toplamları:
  Sütun 1: 15
  Sütun 2: 15
  Sütun 3: 15

Köşegen Toplamları:
  Ana köşegen: 15
  Yan köşegen: 15
```

## Algoritma

Program **Siamese/De la Loubère yöntemini** kullanır:

1. İlk sayı (1) üst satırın ortasına yerleştirilir
2. Sonraki her sayı için:
   - Bir yukarı ve bir sola git (modulo aritmetiği ile)
   - Eğer hücre doluysa, bir önceki hücrenin altına yerleştir
3. n² sayısına kadar devam et

### Kod Yapısı

- `sihirli_kare_olustur(n)`: n×n boyutunda sihirli kare oluşturur
- `kare_yazdir(kare)`: Kareyi düzenli formatta ekrana yazdırır
- `toplam_goster(kare)`: Tüm toplamları doğrular ve gösterir

## Örnekler

### 3×3 Sihirli Kare
```
8  1  6
3  5  7
4  9  2
```
Sihirli Toplam: 15

### 5×5 Sihirli Kare
```
17  24   1   8  15
23   5   7  14  16
 4   6  13  20  22
10  12  19  21   3
11  18  25   2   9
```
Sihirli Toplam: 65

## Sınırlamalar

- Program yalnızca **tek boyutlu** (3, 5, 7, 9, vb.) sihirli kareler oluşturabilir
- Çift boyutlu kareler için farklı algoritmalar gerekir

## Geliştirme Fikirleri

- [ ] Çift boyutlu sihirli kare desteği
- [ ] Grafik arayüz ekleme
- [ ] Dosyaya kaydetme özelliği
- [ ] Farklı sihirli kare algoritmaları
- [ ] Hata kontrolü iyileştirmeleri

## Lisans

Bu proje eğitim amaçlıdır.

## İletişim

Sorularınız için issue açabilirsiniz.

---

**Not**: Bu program ödev/eğitim amaçlı hazırlanmıştır. Sihirli kareler matematiğin ilginç bir alanıdır ve tarih boyunca birçok kültürde kullanılmıştır.