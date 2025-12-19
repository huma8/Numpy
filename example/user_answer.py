import numpy as np

"""

q1array = np.array([5, 10, 15, 20])
print(f"size of array {q1array.size}, shape of array {q1array.shape}")
print("----------------------------------------------------------------")

q2array = np.array(42)
print(f"dimension of the array is {q2array.ndim}")
print("----------------------------------------------------------------")

print(np.__version__)
print("----------------------------------------------------------------")

q4array = np.array([[1, 2, 3], [4, 5, 6]])
print(f"dimensions: {q4array.ndim}, shape: {q4array.shape}, size: {q4array.size}")
print("----------------------------------------------------------------")

q5array = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print(q5array * 3)
print("----------------------------------------------------------------")

q6array = np.array([[1, 0, 0], [0, 1, 0], [0, 0, 1]])
test_vector = np.array([[5], [10], [15]])
print(f"{q6array} \n")
print(np.dot(q6array, test_vector))
print("----------------------------------------------------------------")


t2q1array = np.random.randint(size=(2,3,2), low=0, high=10)
print(t2q1array)
print("----------------------------------------------------------------")

t2q2array = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])
print(t2q2array[0,1,0])
print("----------------------------------------------------------------")


t2q3array = np.zeros(shape=(4,3,2))
print(t2q3array)
print("----------------------------------------------------------------")

t2q4array = np.arange(start=0, stop=24, step=1).reshape((2,3,4))
print(t2q4array)
print("----------------------------------------------------------------")

t2q5array = np.random.rand(4, 3, 2)
ext = t2q5array[0,:,:]
print(f"array :\n{ext}\nshape : {ext.shape}")
print("----------------------------------------------------------------")

t2q6array = np.indices(dimensions=[2,3,2,2])
print(t2q6array.shape)
print("----------------------------------------------------------------")

t3q1array = np.array([1, 2, 3, 4, 5, 6]).reshape((2,3))
print(t3q1array)
print("----------------------------------------------------------------")

t3q2array = np.arange(0,12).reshape((2,2,3))
print(t3q2array)
print("----------------------------------------------------------------")

t3q3array = np.arange(0,10)
print(t3q3array)
try:
    t3q3array.reshape((3,3))
except Exception as e:
    print(f"Hata Raporu: \n{e}")

print("----------------------------------------------------------------")

t3q4array = np.random.randint(low = 0, high = 1, size = (24)).reshape((4,-1))
print(f"Shape: {t3q4array.shape}, Inferred Dimension is {t3q4array.shape[1]}")
print("----------------------------------------------------------------")

t3q5array = np.random.randint(low=0, high=10, size=(3,3))
print(t3q5array)
print(t3q5array.flatten("C"))
print(t3q5array.ravel("F"))
print("----------------------------------------------------------------")

t3q6array = np.zeros(shape=(6, 4))
print(t3q6array)
t3q6array = t3q6array.reshape((3, 2, 4))
print(t3q6array)
t3q6array = t3q6array.reshape((3, 1, 2, 4))
print(t3q6array)
print("----------------------------------------------------------------")

t4q1array = np.array([10, 20, 30, 40, 50])
print(f"Elements from index 1 to 4 {t4q1array[1:4]}")
print("----------------------------------------------------------------")

t4q2array = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print(t4q2array[1, 2])
print("----------------------------------------------------------------")

t4q3array = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print(t4q3array[-1:])
print("----------------------------------------------------------------")

t4q4array = np.random.randint(0,10, size=(3,3))
print(t4q4array)
diag = np.array([0,0,0])
for i in range(3):
    diag[i] = t4q4array[i,i]
print(diag)
#print(t4q4array.diagonal())
print("----------------------------------------------------------------")

t4q5array = np.random.randint(0,10, size=(4,4))
print(t4q5array)
print(t4q5array[-2:, :2])
print("----------------------------------------------------------------")

t4q6array = np.array([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]])
print(t4q6array)
print(t4q6array[::2,::2])
print("----------------------------------------------------------------")

t4q7array = np.random.randint(0,10,size=(4,3,2))
print(t4q7array)
print("\n")
print(t4q7array[::2])
print("----------------------------------------------------------------")

t5q1array = np.array([1, 2, 3, 4])
multiplied = t5q1array * 5
print(t5q1array)
print(multiplied)
print("----------------------------------------------------------------")

t5q2array1 = np.array([1, 2, 3])
t5q2array2 = np.array([4, 5, 6])
added = t5q2array1 + t5q2array2
print(added)
print("----------------------------------------------------------------")

t5q3array = np.array([10, 20, 30, 40])
sub = t5q3array - 5
print(sub)
print("----------------------------------------------------------------")


t5q4array = np.arange(10).reshape((2,-1))
print(t5q4array)
srqt = np.sqrt(t5q4array)
print(srqt)
print("----------------------------------------------------------------")

t5q5array1 = np.arange(5)
t5q5array2 = np.arange(start=5, stop=10)
print(t5q5array1)
print(t5q5array2)
elewise = t5q5array1*t5q5array2
print(elewise)
print("----------------------------------------------------------------")

t5q6array = np.arange(start=-5,stop=5)
print(t5q6array)
#print(t5q6array.__abs__())
print(np.abs(t5q6array))
print("----------------------------------------------------------------")

def allinone(array1:np.array, array2:np.array):
    add = array1 + array2
    sub = array1 - array2
    mult = array1 * array2
    pow = array1 ** array2
    try:
        div = array1 / array2
    except Exception as e:
        div = 0
    result_dic = {"add":add, "sub":sub, "mult":mult, "div":div, "pow":pow}
    return result_dic

t5q7array1 = np.arange(5)
t5q7array2 = np.arange(5)

print(allinone(t5q7array1,t5q7array2))
print("----------------------------------------------------------------")

t6q1array = np.array([1, 2, 3, 4])
print(t6q1array + 10)
print("----------------------------------------------------------------")

t6q2array = np.arange(9).reshape((3,3))
print(t6q2array + 5)
print("----------------------------------------------------------------")


t6q3array = np.arange(12).reshape((3,4))
temp = np.arange(4)
sum = t6q3array + temp
print(sum)
print("----------------------------------------------------------------")

t6q4array = np.arange(12).reshape((4,3))
temp = np.arange(3)
print(t6q4array + temp)
print("----------------------------------------------------------------")


t6q5array1 = np.array((4, 1, 3))
t6q5array2 = np.array((1, 2, 3))
print(t6q5array1 + t6q5array2)
print("----------------------------------------------------------------")

print("broadcasting rules - dimensions must be equal or one of them must be 1")
print("----------------------------------------------------------------")

t7q1array = np.zeros(shape=(3,3))
print(t7q1array)
print("----------------------------------------------------------------")

t7q2array = np.ones(shape=(2,4))
print(t7q2array)
print("----------------------------------------------------------------")

t7q3array = np.full(shape=(2,2,2), fill_value=7)
print(t7q3array)
print("----------------------------------------------------------------")

t7q4array = np.linspace(0,10,5)
print(t7q4array)
print("----------------------------------------------------------------")

t7q5array = np.arange(0,15,3)
print(t7q5array)
print("----------------------------------------------------------------")

t7q6array = np.eye(4)
print(t7q6array)
print("----------------------------------------------------------------")


def statisticfunc(shape:np.shape, start:int, end:int):
    temp = np.random.randint(start, end, size=shape)
    diction = {"mean":temp.mean(), "std": temp.std(), "min": temp.mean(), "max": temp.max()}
    return temp, diction

t7q7array, statistics = statisticfunc((3,2,4), 0, 15)
print(f"Array: {t7q7array} \nStatistic: {statistics}")
print("----------------------------------------------------------------")

t8q1array = np.array([1, 2, 3, 4, 5])
print(f"Sum of them: {t8q1array.sum()}")
print("----------------------------------------------------------------")

t8q2array = np.array([10, 5, 8, 20, 3])
print(f"Min: {t8q2array.min()}, Max: {t8q2array.max()}")
print("----------------------------------------------------------------")

t8q3array = np.array([2, 4, 6, 8])
print(f"Mean: {t8q3array.mean()}")
print("----------------------------------------------------------------")

t8q4array = np.arange(0,9).reshape((3,3))
print(f"row1: {np.sum(t8q4array[0])}")
print(f"row1: {np.sum(t8q4array[1])}")
print(f"row1: {np.sum(t8q4array[2])}")
#bakınız Solution 8.4
print("----------------------------------------------------------------")

t8q5array = np.random.randint(0,10,size=(2,5))
print(f"{t8q5array}")
print(f"Max number: {t8q5array.max()}")
print(f"Index of the max number: {t8q5array.argmax()}")
print("----------------------------------------------------------------")

t8q6array = np.random.rand(3, 4)*10
print(f"Array: \n{t8q6array}")
print(f"Standart deviation along rows: \n{t8q6array.std(0)}")
print("----------------------------------------------------------------")

t8q7array = np.random.rand(2, 5, 3)
means1 = np.mean(t8q7array,axis=0)
means2 = np.mean(t8q7array,axis=1)
means3 = np.mean(t8q7array,axis=2)
print(f"Array : {t8q7array.shape}")
print(f"Mean axis0 : {means1.shape}")
print(f"Mean axis1 : {means2.shape}")
print(f"Mean axis2 : {means3.shape}")
#yüzler, satırlar, sütünlar herhangi biri birleştiğinde sadece diğerleri kalır.
#2 yüz birleşirse tek yüz kalır yani artık bahsetmeye gerek kalmaz. (5,3)
print("----------------------------------------------------------------")

t9q1array = np.array([1, 2, 3, 4, 5, 6])
print(f"Array: \n{t9q1array}")
print(f"Elements greater than 3 : \n{t9q1array[t9q1array > 3]}")
print("----------------------------------------------------------------")

t9q2array = np.array([10, 15, 8, 23, 4, 16, 40])
print(f"Array: \n{t9q2array}")
print(f"Elements that are even : \n{t9q2array[t9q2array % 2 == 0]}")
print("----------------------------------------------------------------")

t9q3array = np.array([1, 2, 3, 4, 5])
print(f"Array: \n{t9q3array}")
print(f"Elements less than 4 : \n{t9q3array[t9q3array < 4]}")
print("----------------------------------------------------------------")


t9q4array =  np.random.rand(4,6)*20
print(f"Array: \n{t9q4array}")
print(f"Elements between 5 and 15 : \n{t9q4array[(t9q4array >= 5) & (t9q4array <= 15)]}")
print("----------------------------------------------------------------")

t9q5array = np.random.randint(-10,10, (1,2))
print(f"Array: \n{t9q5array}")
print(f"Replaced Negatives: \n{np.where(t9q5array < 0, 0, t9q5array)}")
print("----------------------------------------------------------------")

t9q6array = np.random.randint(-10,20, (3,5))
print(f"Array: \n{t9q6array}")
#print(f"Ceil to 99: \n{np.where(t9q6array > 10, 99, t9q6array)}")
t9q6array[t9q6array > 10] = 99  #boolean indexing [true, false, true]
print(f"Ceil to 99: \n{t9q6array}")
print("----------------------------------------------------------------")

t9q7array = np.arange(0,10,1)
#bkz: Solution 9.7
print("----------------------------------------------------------------")

t10q1array = np.random.rand(5)
print(f"random floats : \n{t10q1array}")
print("----------------------------------------------------------------")

t10q2array = np.random.randint(1,100,10)
print(f"random ints : \n{t10q2array}")
print("----------------------------------------------------------------")

np.random.seed(42)
t10q3array = np.random.randint(1,100,10)
print(f"random ints : \n{t10q3array}")
print("----------------------------------------------------------------")

np.random.seed()    #tekrar random hale getirildi
#uniform
t10q4array = np.random.default_rng()
print(f"random floats : \n{t10q4array.uniform(5,15, (3,3))}")
print("----------------------------------------------------------------")

np.random.seed(42)
t10q5array = np.random.randint(1,100,10)
print(f"Array : \n{t10q5array}")
np.random.seed()
np.random.shuffle(t10q5array)
print(f"Shuffle : \n{t10q5array}")
print("----------------------------------------------------------------")

t10q6array = np.random.randint(1,100,10)
choosed_ones = np.random.choice(t10q6array,3,True)
print(f"random ints : \n{t10q6array}")
print(f"choices : \n{choosed_ones}")
print("----------------------------------------------------------------")

# WARNING! *normal_params başına koyduğumuz yıldız sayesinde
# tuple’u açıp ayrı ayrı argüman olarak gönderir
def distro_random(size = 1000, normal_params = (0,1), uniform_params = (0,100), binomial_params = (10,0.25)):
    #generate different random distributions
    dictionary = {
        "normal" : np.random.normal(*normal_params,size=size),
        "uniform" : np.random.uniform(*uniform_params, size=size),
        "binomial" : np.random.binomial(*binomial_params, size=size)
    }
    return dictionary

dictionary = distro_random()

for key, value in dictionary.items():
    print(f"{key} : {value[:5]}")
print("----------------------------------------------------------------")

t11q1array = np.array([1, 2, 3, 4, 5])
np.save("example\\saves\\array1", t11q1array)
print("----------------------------------------------------------------")

t11q2array = np.load("example\\saves\\array1.npy")
print(t11q2array)
print("----------------------------------------------------------------")

print("The file format is .npy")
print("----------------------------------------------------------------")

np.savez("example\\saves\\arraymult1", t10q6array,t11q2array)

t11q4array = np.load("example\\saves\\arraymult1.npz")
print(f"first argument : {t11q4array["arr_0"]}, \nsecond argument : {t11q4array["arr_1"]}")
print("----------------------------------------------------------------")

print(".npz_compressed is for bigger files but its slower than .npz")
print("----------------------------------------------------------------")


#bkz Solution 11.6
print("----------------------------------------------------------------")

t12q1array = np.array([1, 2, 3], dtype=np.int16)
print(t12q1array.dtype)
print(t12q1array.nbytes)
print("----------------------------------------------------------------")

t12q2array = np.array([1.5, 2.7, 3.14])
print(t12q2array.dtype)
print(t12q2array.nbytes)
t12q2array = t12q2array.astype(np.int32)
print(t12q2array.dtype)
print(t12q2array.nbytes)
print("----------------------------------------------------------------")

t12q3array = np.array([1.5, 2.7, 3.14])
print(f"default float type is : {t12q3array.dtype}")
print("----------------------------------------------------------------")

t12q4array = np.array([1.5, 2.7, 3.14])
print(f"default nbyte is : {t12q4array.nbytes}")
print("----------------------------------------------------------------")

t12q5array = np.array([-1.5, 2.7, 3.14, 0.0])
t12q5array = t12q5array.astype(np.bool)
print(f"default nbyte is : {t12q5array}")
print("----------------------------------------------------------------")

t12q6array = np.array(["hello", "world", "numpy"], dtype=np.str_)
print(f"string : {t12q6array}, dtype : {t12q6array.dtype}")
print("----------------------------------------------------------------")

t12q7array = np.array(["true", 0 ,1.5, False, ("ali","veli","zeki")], dtype=np.object_)
print(f"array : {t12q7array}, dtype : {t12q7array.dtype} \nNormal python dizi mantığı ile çalışır, verimliliği azalır.")
print("----------------------------------------------------------------")

"""
