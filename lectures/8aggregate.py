import numpy as np
from arrays import array_basic, array1

# datayı özetleri ve genelleme değerleri olarak döndürür.

print(array_basic.sum())        #toplamı
print(np.sum(array1, axis=2))   #dimensiona göre toplam
print(array_basic.mean())       #ortalaması
print(array_basic.var())        #standart sapma
print(array_basic.std())        #varyans / çeşitlilik
print(array_basic.min())        #minimum değer
print(array_basic.max())        #maximum değer
print(array_basic.argmin())     #minimum değer indexi
print(array_basic.argmax())     #maximum değer indexi

"""
Bu belge, NumPy'da bulunan toplama (aggregation) fonksiyonlarını gösterir.
Bu fonksiyonlar, dizi verilerinin özet istatistiklerini hesaplamak için kullanılır.

array_basic = np.array([2,0,1,3]) için adım adım hesaplamalar:
- sum(): 2+0+1+3 = 6 (dizideki tüm elemanların toplamı)
- mean(): (2+0+1+3)/4 = 1.5 (aritmetik ortalama)
- var(): varyans = ((2-1.5)²+(0-1.5)²+(1-1.5)²+(3-1.5)²)/4 = (0.25+2.25+0.25+2.25)/4 = 1.25
- std(): standart sapma = √varyans = √1.25 ≈ 1.118
- min(): min(2,0,1,3) = 0 (dizideki en küçük değer)
- max(): max(2,0,1,3) = 3 (dizideki en büyük değer)
- argmin(): 0 değeri indeks 1'de yer alır → 1
- argmax(): 3 değeri indeks 3'te yer alır → 3

Diğer fonksiyonlar:
- np.sum(array, axis=n): Belirli bir eksen boyunca toplama yapar (çok boyutlu diziler için)
- argmin(): Dizideki en küçük değerin indeksini (konumunu) döndürür
- argmax(): Dizideki en büyük değerin indeksini (konumunu) döndürür

Bu fonksiyonlar çok boyutlu dizilerde de çalışabilir ve axis parametresi ile
belirli boyutlar boyunca işlem yapılabilir. Özet istatistikleri hesaplamak
ve veri analizi yapmak için çok kullanışlıdırlar.
"""
