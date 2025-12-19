import numpy as np
#şartı sağlayan dizi elemanlarını seçmeyi sağlar.

ages = np.array([[21, 17, 19, 20, 16, 30, 18, 65],
                 [39, 22, 15, 99, 18, 19, 20, 21]])

teenagers = ages[ages < 18]
adults = ages[(ages >= 18) & (ages < 65)]
seniors = ages[ages >= 65]
evens = ages[ages % 2 == 0]
odds = ages[ages % 2 != 0]

print(odds)
print("\n\n")

#elemanı şartla seçip, şartı sağlamayanı istenen sayılar ile değiştirmek. Yavaştır, sadece shape bozulmasın diye dikkat et. 
#               condition   array   broadcast
adults = np.where(ages > 18, ages, 0)
print(adults)