import numpy as np
from arrays import array_basic, array_fracted

#Scalar Arithmetic      # -, +, *, **, /
#Yönü olmayan, sadece büyüklüğü olan verilere skaler denir. üzerinde toplama, cıkarma vb. yapılabilir.
print(array_basic - 2)
print("\n\n")

#Vectorize Math Functions
#absolute, sqrt, ceil, floor, round, multiply gibi fonksiyonlar kullanılabilir.
print(np.multiply(array_fracted, np.pi))
print("\n\n")

#Element-wise Aritmetic # + - * ** /
print(array_basic * array_fracted)
print("\n\n")

#Comparison Operators   # > < = !
#birbirleri ile karşılaştırmalar yapabilirsin döngü içerisinde.
array_basic[array_basic < 2] = 0
print(array_basic)

