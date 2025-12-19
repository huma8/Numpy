import numpy as np
from arrays import array1, array2, array_basic, array_fracted

#kaydetmek
#np.save("saves/array1", array1)

#yüklemek
loaded_array1 = np.load("saves/array1.npy")
print(loaded_array1)
print("\n")

#çoklu kayıt
#np.savez("saves/multiple_arrays", array1, array2, array_basic, array_fracted)
#fazla datayı sıkıştırma. az yer kaplar, yavaş yüklenir ve çalışır.
#np.savez_compressed("saves/multiple_arrays_compressed", array1, array2, array_basic, array_fracted)


loaded_mult = np.load("saves/multiple_arrays_compressed.npz")
print(loaded_mult)
#argumanları bu şekilde indexle döndürebiliriz.
arr0 = loaded_mult["arr_0"]
print(arr0)

#aslında yaptığımız şey dizi içerisine dizi kaydetmekti.