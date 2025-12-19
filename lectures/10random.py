import numpy as np

#random number generator    #sabit seed atayabilirsin.
rng = np.random.default_rng()
#       sayı    min     max     dimension ayar ve sayısı
print(rng.integers(low=0, high=101, size=(2,3,2)))
print("\n\n")

#sayıların gelme olasılığı eşit hale gelir. pek rastgele sayılmaz ama herkese hak gelir.
np.random.seed(seed=1)
array = np.random.uniform(low=0, high=10, size=(4,3))
print(array)
print("\n")

#sayılar aynı olmasına rağmen karmayı sağlar.
np.random.default_rng().shuffle(array)
print(array)
print("\n")

#dizi arasından seçmeyi sağlar.
chosen_one = np.random.default_rng().choice(array, size=1)
print(chosen_one)
