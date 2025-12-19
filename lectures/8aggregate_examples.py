import numpy as np

# Örnek array: 2D günlük satış verisi (4 gün, 3 ürün)
sales = np.array([
    [100, 200, 150],
    [50,  80,  70],
    [120, 90,  60],
    [200, 150, 100]
])

print("Sales array:\n", sales)

# 1️⃣ Toplam
total = sales.sum()
print("\nTotal sales:", total)  # tüm günlerin toplamı
# Hesaplama: 100+200+150+50+80+70+120+90+60+200+150+100 = 1270

# 2️⃣ Boyuta göre toplam (her gün toplam satış)
daily_total = np.sum(sales, axis=1)
print("Daily total sales:", daily_total)
# Hesaplama: [100+200+150, 50+80+70, 120+90+60, 200+150+100] = [450, 200, 270, 450]

# 3️⃣ Ortalama
avg = sales.mean()
print("Average sales:", avg)
# Hesaplama: 1270 / 12 = 105.8333

# 4️⃣ Varyans
variance = sales.var()
print("Variance of sales:", variance)
# Hesaplama: ((100-105.833)^2 + ... + (100-105.833)^2) / 12 ≈ 3234.722

# 5️⃣ Standart sapma
std_dev = sales.std()
print("Standard deviation:", std_dev)
# Hesaplama: sqrt(3234.722) ≈ 56.88

# 6️⃣ Minimum değer
min_val = sales.min()
print("Minimum sale:", min_val)
# Hesaplama: 50

# 7️⃣ Maximum değer
max_val = sales.max()
print("Maximum sale:", max_val)
# Hesaplama: 200

# 8️⃣ Minimum değer indexi (flattened)
min_idx = sales.argmin()
print("Index of minimum sale (flattened):", min_idx)
# Hesaplama: 50, flattened array: [100,200,150,50,80,70,120,90,60,200,150,100] → index=3

# 9️⃣ Maximum değer indexi (flattened)
max_idx = sales.argmax()
print("Index of maximum sale (flattened):", max_idx)
# Hesaplama: 200, flattened array: [100,200,150,50,80,70,120,90,60,200,150,100] → index=1 (ilk 200)
