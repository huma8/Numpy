import numpy as np

array = np.array(
    [
        [[1,2], 
         [0,9],
         [1,2],
         [0,9]],


        [[5,1], 
         [2,8],
         [1,2],
         [0,9]],


        [[1,2], 
         [0,5],
         [0,9],
         [1,2],]
    ]
    )

print(array)
print(array.size)
print(array.shape)

print("her genişliğin(3) satırları (4) ve onların da sütünları(2) var. Yani bir küpü düşün. 4 satırlı 3 sütünlu ve bu düzenin arka arkaya 3 kere tekrar ettiğini")
print("küpün bir parçasını koparırsan küp dağılır. [1, ] yazması gereken yerde [5,'_'] kullanırsın."+"\n\n"+ "index sistemi çalışıyor burada da") 
print(array[0][3][1])
print(array[0,3,1])
