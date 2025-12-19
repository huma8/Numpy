import numpy as np

# zeros = 0, ones = 1
array = np.zeros((4,3,2))
# full((dimension), number) ile dizi oluşturup içine doldurabilirsin.
# empty((dimension)) daha hızlıdır. diziyi oluşturmak sonra doldurmak içindir. yer ayırtmak gibidir, önce yer ayırt sonra istediğini oturt.
# arange(start, stop, step) diziyi slicing de yaptığımız gibi tarzda oluşturmak istersen.
# linspace(start, stop, number) start-stop noktaları arasında number kadar durak seç(lineer space). sayılar arası uzaklıklarını buna göre seçer.
array = np.linspace(0,15,4)
print(array)
print(array.shape)

# eye(num) num sayıda row*column oluşturur hepsini 0 la doldurur 0*0, 1*1, 2*2, 3*3 ... num*num gibi indexlere kadar 1 doldurur. şuan ihtiyacın yok

