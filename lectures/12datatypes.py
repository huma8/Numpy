import numpy as np
from arrays import array_fracted
"""
dtype = Keyword argument that tells NumPy what kind of values are stored in an array
Otherwise NumPy guesses the best data type based on your data
Manually setting dtype improves performance
& is more memory efficient (especially when working with large data sets)

integer (int8, int16, int32, int64)
float (float16, float32, float64)
boolean (bool_)
string (str_)
object (object_)

int8 = -128 to 127
int16 = –32,768 to 32,767
int32 = –2,147,483,648 to 2,147,483,647
int64 = –9.22e18 to 9.22e18

float16 = ~3-4 decimal digit precision
float32 = ~7-8 decimal digit precision
float64 = ~15-17 decimal digit precision
"""

#data türünün büyüklüğü kaldırabilmesi önemli mesela nbytes = 128, dtype = int8 ise çalışmaz çünkü yer yok
array_basic = np.array([2,0,1,3], np.int16)
#                       array,    data type
print(array_basic)
print(f"dizinin datatipi {array_basic.dtype}")
print(f"dizinin byte sayısı {array_basic.nbytes} \n\n\n")


#float sayılarda 16, 32, 64 olarak gider çünkü 1 byte + 1 byte formatındadır.
array_basic = np.array([2,0.8,1.7,3], dtype=np.float64)
print(array_basic)
print(f"dizinin datatipi {array_basic.dtype}")
print(f"dizinin byte sayısı {array_basic.nbytes} \n\n\n")


#karakter sayısına göre dtype = "<U(number)" kullanılabilir.
array_basic = np.array([2015,10,127,3], dtype=np.str_)
print(array_basic)
print(f"dizinin datatipi {array_basic.dtype}")
print(f"dizinin byte sayısı {array_basic.nbytes} \n\n\n")


#data türlerini karışık halde kullanabilmeni sağlar ama hız avantajını ortadan kaldırır.
array_basic = np.array([2.015, 10, "araba", True], dtype=np.object_)
print(array_basic)
print(f"dizinin datatipi {array_basic.dtype}")
print(f"dizinin byte sayısı {array_basic.nbytes} \n\n\n")


#astype komutu ile hali hazırda var olan bir dizinin datatipini değiştirebilirsin. Veri kaybı yaşanabilir dikkat et.
print(array_fracted)
print(f"dizinin datatipi {array_fracted.dtype}")
print(f"dizinin byte sayısı {array_fracted.nbytes} \n")

array_fracted = array_fracted.astype(dtype=np.int8)
print(array_fracted)
print(f"dizinin datatipi {array_fracted.dtype}")
print(f"dizinin byte sayısı {array_fracted.nbytes} \n\n\n")