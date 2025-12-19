import numpy as np

array_basic = np.array([2,0,1,3])
array_fracted = np.array([-1.98, 2.45, 3.1, 4.8])

array1 = np.array(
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

array2 = array1.reshape(6,2,2)