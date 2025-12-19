from arrays import array2

# array[n dimension, n-1 dimension ...]     ELEMAN seçimi
print(array2)
print("\n\n\n")
print(array2[2])
print("\n")
print(array2[2,1])
print("\n")
print(array2[2,1,1])
print("\n\n\n--------------------------------------------------")

# array[start:end:step]                     ROW seçimi
print(array2[0:: 1])
print("\n\n\n")
# array[:1:1], array[0::], array[::-1]
print(array2[::1])
print("\n\n\n--------------------------------------------------")

# array[(nd)start:end:step, (nd-1)start:end:step]     COLUMN seçimi

print(array2[::,-1,0])
#baştan sona tüm yüzleri dahil et(::), en son satırı(-1) dahil et, birinci(0 index) sütünu seç
# -1 sonuncu anlamındadır. "0:-1" sona kadar devam et sonuncuyu dahil etme demektir.
# bunun yanında sadece ":" işareti ise kalan tüm elemanlar anlamındadır.

