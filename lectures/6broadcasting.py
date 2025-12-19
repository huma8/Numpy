import numpy as np
#docs/broadcasting-1.png
#docs/broadcasting-2.png

#bir dizinin dimension boyutu diğerininki ile

# 4x3'lük bir dizi oluşturalım
a = np.array([[1, 2, 3],
              [4, 5, 6],
              [7, 8, 9],
              [10, 11, 12]])

# Skaler bir değer
b = 100

# Broadcasting sayesinde skaler değeri tüm diziye ekleyebiliriz
c = a + b

print("Orijinal Dizi (a):\n", a)
print("\nSkaler Değer (b):", b)
print("\nBroadcasting ile Toplama Sonucu (c):\n", c)

# Başka bir örnek: 1x3'lük bir diziyi 4x3'lük bir diziye ekleme
d = np.array([1, 0, 1])
e = a + d
print("\n1x3 Boyutlu Dizi (d):\n", d)
print("\nBroadcasting ile Dizi Toplama Sonucu (e):\n", e)

# --- Broadcasting Hatası Örneği (Resimlerden Alınan) ---
# Aşağıdaki örnek, broadcasting kurallarının uymadığı ve hataya yol açtığı bir durumu gösterir.

# (4, 4) şeklinde bir dizi
array1 = np.array([[1, 2, 3, 4],
                   [5, 6, 7, 8],
                   [9, 10, 11, 12],
                   [13, 14, 15, 16]])

# (4, 2) şeklinde bir dizi
array2 = np.array([[1, 2],
                   [2, 3],
                   [3, 4],
                   [4, 5]])

print("\n--- Hatalı Broadcasting Örneği ---")
print("array1'in şekli:", array1.shape)
print("array2'nin şekli:", array2.shape)

try:
    # Farklı şekillere sahip bu iki dizi çarpıldığında hata alınacaktır.
    # NumPy, boyutları sağdan sola karşılaştırır:
    # array1: (4, 4)
    # array2: (4, 2)
    # En sağdaki boyutlar (4 ve 2) ne eşit ne de biri 1 olmadığı için broadcasting yapılamaz.
    result = array1 * array2
    print(result)
except ValueError as err:
    print(f"\nİşlem sırasında beklenen hata oluştu:\n{err}")
    print("\nAçıklama: 'array1' ve 'array2' dizileri uyumlu değil.")
    print("Broadcasting işlemi için, boyutlar sağdan sola karşılaştırıldığında ya eşit olmalı ya da biri 1 olmalıdır.")
    print("Bu durumda en sağdaki boyutlar (4 ve 2) uyumlu değildir.")

#docs/broadcasting-3.png
# 3 boyutlu dizilerde broadcasting örneği
print("\n--- 3 Boyutlu Dizilerde Broadcasting ---")

# (2, 3, 4) şeklinde bir 3D dizi
array_3d = np.array([[[1, 2, 3, 4],
                      [5, 6, 7, 8],
                      [9, 10, 11, 12]],

                     [[13, 14, 15, 16],
                      [17, 18, 19, 20],
                      [21, 22, 23, 24]]])

# (1, 1, 4) şeklinde bir 3D dizi (sadece son boyut farklı)
array_3d_2 = np.array([[[10, 20, 30, 40]]])

print("3D Dizi (array_3d) şekli:", array_3d.shape)
print("Diğer 3D Dizi (array_3d_2) şekli:", array_3d_2.shape)

# Broadcasting ile toplama işlemi
result_3d = array_3d + array_3d_2
print("Broadcasting sonucu şekli:", result_3d.shape)

print("\nOrijinal 3D Dizi:\n", array_3d)
print("\nKüçük 3D Dizi:\n", array_3d_2)
print("\nBroadcasting ile Toplama Sonucu:\n", result_3d)

# Başka bir örnek: 2D diziyi 3D diziye broadcasting
print("\n--- 2D Diziyi 3D Diziye Broadcasting ---")

# (2, 1, 1) şeklinde bir 2D dizi - broadcasting sırasında (2, 1, 1) gibi davranır
array_2d_3d = np.array([[[100]], [[200]]])

print("3D Dizi (array_3d) şekli:", array_3d.shape)
print("2D Dizi (array_2d_3d) şekli:", array_2d_3d.shape)

# 3D dizi (2, 3, 4) ile 3D dizi (2, 1, 1) broadcasting
# (2, 1, 1) -> Broadcasting sırasında (2, 3, 4) ile eşleşir
result_2d_3d = array_3d + array_2d_3d
print("Sonuç şekli:", result_2d_3d.shape)
print("\n3D Dizi + 3D Dizi (2, 1, 1) Broadcasting Sonucu:\n", result_2d_3d)

# Broadcasting kurallarının özeti
print("\n--- Broadcasting Kuralları Özeti ---")
print("1. Dizilerin boyutları sağdan sola doğru karşılaştırılır.")
print("2. Boyutlar eşitse veya biri 1 ise broadcasting mümkündür.")
print("3. Boyutlardan biri 1 olduğunda, bu boyut diğer dizinin boyutuna uyum sağlar.")
print("4. Tüm boyutlar uyumluysa işlem yapılabilir.")
print("5. Broadcasting uyumsuz durumlarda ValueError hatası verilir.")

