from arrays import array1

print(array1)
print(array1.shape)
print(str(array1.size) + "\n\n")

array1 = array1.reshape(2,2,-1)

print("size değiştirmeden istediğimiz şekle sokabiliyoruz. sadece son 1 taneyi -1 yapabiliyorsun(kendi dolduruyor kalan sayıda). küpü söküp farklı şekilde tekrar taktığını düşün.")
print(array1.shape)
print(array1)
print(array1.size)
