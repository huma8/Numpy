"""
Advanced NumPy Topics - Comprehensive Lecture
=============================================

This lecture covers advanced NumPy topics that extend beyond basic array operations.
We'll explore sophisticated features that enable efficient scientific computing and data analysis.

"""

import numpy as np
import numpy.ma as ma
from numpy.lib.stride_tricks import as_strided


print("="*80)
print("ADVANCED NUMPY LECTURE")
print("="*80)

print("\n" + "="*60)
print("TOPIC 1: STRUCTURED ARRAYS AND RECORD ARRAYS")
print("="*60)

print("""
Structured arrays allow you to define arrays with multiple fields of different data types,
similar to C structs or database records. They're useful for storing heterogeneous data
in a single array structure.
""")

# Example: Creating a structured array
print("Example 1.1: Creating a structured array")
# Define the data type with multiple fields
person_dtype = np.dtype([
    ('name', 'U10'),      # Unicode string, max 10 chars
    ('age', 'i4'),        # 32-bit integer
    ('weight', 'f8'),     # 64-bit float
    ('is_student', '?')   # Boolean
])

# Create the structured array
people = np.array([
    ('Alice', 25, 65.5, True),
    ('Bob', 30, 80.2, False),
    ('Charlie', 22, 70.0, True)
], dtype=person_dtype)

print("Structured array:")
print(people)
print(f"\nAccessing 'name' field: {people['name']}")
print(f"Accessing 'age' field: {people['age']}")
print(f"Filtering students: {people[people['is_student']]}")

print("\nExample 1.2: Using structured arrays for tabular data")
# Simulate a simple dataset
sales_dtype = np.dtype([
    ('date', 'U20'),
    ('product_id', 'i4'),
    ('quantity', 'i4'),
    ('price', 'f8')
])

sales = np.array([
    ('2023-01-01', 1, 5, 29.99),
    ('2023-01-02', 2, 3, 19.99),
    ('2023-01-03', 1, 2, 29.99),
    ('2023-01-04', 3, 1, 49.99)
], dtype=sales_dtype)

print("Sales data:")
print(sales)
print(f"\nTotal revenue: {np.sum(sales['quantity'] * sales['price'])}")

print("\n" + "="*60)
print("TOPIC 2: MASKED ARRAYS")
print("="*60)

print("""
Masked arrays are specialized arrays that allow you to handle missing or invalid data
by marking certain elements as 'masked'. Operations on masked arrays automatically
ignore the masked elements.
""")

print("Example 2.1: Creating and using masked arrays")
# Create data with some invalid values
data = np.array([1.0, 2.0, -999.0, 4.0, 5.0, -999.0, 7.0])  # -999 represents missing values

# Create mask where True means the value is invalid
mask = (data == -999.0)
masked_data = ma.masked_array(data, mask=mask)

print(f"Original data: {data}")
print(f"Mask: {mask}")
print(f"Masked array: {masked_data}")
print(f"Mean of valid values: {masked_data.mean()}")
print(f"Standard deviation of valid values: {masked_data.std()}")

print("\nExample 2.2: Working with masked arrays in calculations")
# More complex example with 2D data
matrix = np.random.rand(4, 4) * 100
matrix[1, 2] = np.nan  # Invalid value
matrix[2, 0] = np.inf  # Another invalid value

# Create a masked array
mask_2d = np.isnan(matrix) | np.isinf(matrix)
masked_matrix = ma.masked_array(matrix, mask=mask_2d)

print(f"Original matrix:\n{matrix}")
print(f"Masked matrix:\n{masked_matrix}")
print(f"Mean per row (ignoring invalid): {masked_matrix.mean(axis=1)}")

print("\nExample 2.3: Common masked array operations")
# Create another example
values = np.array([10, 20, 30, 40, 50])
mask = [False, True, False, True, False]  # Mask 20 and 40
masked_vals = ma.masked_array(values, mask=mask)

print(f"Values: {values}")
print(f"Masked: {masked_vals}")
print(f"Count of valid values: {masked_vals.count()}")
print(f"Compressed (valid values only): {masked_vals.compressed()}")
print(f"Filled with -1: {masked_vals.filled(-1)}")

print("\n" + "="*60)
print("TOPIC 3: STRIDE MANIPULATION")
print("="*60)

print("""
Array strides determine how many bytes to step in each dimension when traversing the array.
Understanding and manipulating strides can lead to very efficient operations, especially
for tasks like sliding window calculations.
""")

print("Example 3.1: Understanding array strides")
arr = np.arange(12, dtype=np.int32).reshape(3, 4)
print(f"Array:\n{arr}")
print(f"Shape: {arr.shape}")
print(f"Strides: {arr.strides} bytes")  # Number of bytes to step in each dimension
print(f"Item size: {arr.itemsize} bytes per element")

print("\nExample 3.2: Creating sliding windows using stride tricks")
def sliding_window(arr_1d, window_size):
    """
    Create sliding windows of specified size from 1D array using stride tricks
    """
    if window_size > len(arr_1d):
        raise ValueError("Window size must be smaller than array length")
    
    shape = (len(arr_1d) - window_size + 1, window_size)
    strides = (arr_1d.strides[0], arr_1d.strides[0])
    return as_strided(arr_1d, shape=shape, strides=strides)

# Example with a time series
time_series = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
windows = sliding_window(time_series, 3)

print(f"Original series: {time_series}")
print(f"Windows of size 3:\n{windows}")

# Calculate rolling average
rolling_avg = np.mean(windows, axis=1)
print(f"Rolling average (window=3): {rolling_avg}")

print("\nExample 3.3: Image processing with stride tricks")
def extract_patches(image, patch_shape):
    """Extract patches from an image using stride tricks"""
    from numpy.lib.stride_tricks import as_strided
    
    i_h, i_w = image.shape
    p_h, p_w = patch_shape
    
    shape = (i_h - p_h + 1, i_w - p_w + 1, p_h, p_w)
    strides = (image.strides[0], image.strides[1], image.strides[0], image.strides[1])
    
    return as_strided(image, shape=shape, strides=strides)

# Create a small "image"
image = np.arange(20, dtype=float).reshape(4, 5)
patches = extract_patches(image, (2, 2))

print(f"Original 'image':\n{image}")
print(f"Shape of patches array: {patches.shape}")
print(f"First few patches:\n{patches[0, 0]} and {patches[0, 1]}")

print("\n" + "="*60)
print("TOPIC 4: FAST FOURIER TRANSFORM (FFT)")
print("="*60)

print("""
The Fast Fourier Transform (FFT) converts signals from the time domain to the frequency domain,
allowing analysis of frequency components. This is essential for signal processing applications.
""")

print("Example 4.1: Basic FFT of a composite signal")
# Create a time vector
t = np.linspace(0, 1, 500, endpoint=False)

# Create a composite signal (sum of sine waves)
signal = (np.sin(2 * np.pi * 5 * t) +      # 5 Hz component
          0.5 * np.sin(2 * np.pi * 10 * t) +  # 10 Hz component
          0.3 * np.sin(2 * np.pi * 20 * t))    # 20 Hz component

# Compute FFT
fft_result = np.fft.fft(signal)
magnitudes = np.abs(fft_result)
frequencies = np.fft.fftfreq(len(t), t[1] - t[0])

# Only plot first half (due to symmetry)
half_idx = len(frequencies) // 2
print(f"Signal created with components at 5, 10, and 20 Hz")
print(f"FFT computed successfully, shape: {fft_result.shape}")

# Find dominant frequencies
dominant_indices = np.argpartition(magnitudes[:half_idx], -5)[-5:]
dominant_frequencies = frequencies[dominant_indices]
print(f"Detected dominant frequencies: {np.sort(dominant_frequencies)} Hz")

print("\nExample 4.2: 2D FFT for image processing")
# Create a 2D signal (like a simple image pattern)
x = np.linspace(0, 4*np.pi, 64)
y = np.linspace(0, 4*np.pi, 64)
X, Y = np.meshgrid(x, y)
image_2d = np.sin(X) * np.cos(Y) + 0.5 * np.sin(3*X + 2*Y)

# Apply 2D FFT
fft_2d = np.fft.fft2(image_2d)
fft_shifted = np.fft.fftshift(fft_2d)  # Center the low frequencies

print(f"2D FFT shape: {fft_2d.shape}")
print(f"Max frequency magnitude: {np.max(np.abs(fft_2d))}")

print("\nExample 4.3: Filtering frequencies")
# Create a noisy signal
clean_signal = np.sin(2 * np.pi * 10 * t)
noise = 0.3 * np.random.random(len(t))
noisy_signal = clean_signal + noise

# FFT, filter high frequencies, inverse FFT
noisy_fft = np.fft.fft(noisy_signal)
# Zero out high frequency components (simple low-pass filter)
filter_mask = np.abs(frequencies) < 15
filtered_fft = noisy_fft * filter_mask
filtered_signal = np.fft.ifft(filtered_fft).real

print(f"Original clean signal, noisy signal, and filtered signal created")
print(f"Noise reduction: {np.std(clean_signal - noisy_signal):.3f} -> {np.std(clean_signal - filtered_signal):.3f}")

print("\n" + "="*60)
print("TOPIC 5: SET OPERATIONS")
print("="*60)

print("""
NumPy provides efficient set operations for arrays, including finding unique values,
intersections, unions, and differences between arrays.
""")

print("Example 5.1: Basic set operations")
arr1 = np.array([1, 2, 3, 4, 5, 4, 3])  # Has duplicates
arr2 = np.array([4, 5, 6, 7, 8])

print(f"Array 1: {arr1}")
print(f"Array 2: {arr2}")

# Unique elements
unique1 = np.unique(arr1)
print(f"Unique elements in arr1: {unique1}")

# Intersection
intersection = np.intersect1d(arr1, arr2)
print(f"Intersection: {intersection}")

# Union
union = np.union1d(arr1, arr2)
print(f"Union: {union}")

# Set difference
diff1_2 = np.setdiff1d(arr1, arr2)  # Elements in arr1 but not in arr2
diff2_1 = np.setdiff1d(arr2, arr1)  # Elements in arr2 but not in arr1
print(f"Elements in arr1 but not in arr2: {diff1_2}")
print(f"Elements in arr2 but not in arr1: {diff2_1}")

print("\nExample 5.2: Membership testing")
# Test which elements of arr1 are in arr2
membership = np.isin(arr1, arr2)
print(f"Elements of arr1 in arr2: {membership}")
print(f"Values from arr1 in arr2: {arr1[membership]}")

print("\nExample 5.3: Practical application - finding common customers")
# Simulate customer IDs in two different stores
store_a = np.array([101, 102, 105, 108, 110, 112, 115])
store_b = np.array([103, 105, 107, 110, 111, 115, 118])
store_c = np.array([102, 105, 110, 113, 115, 119, 120])

# Customers in all three stores
common_all = np.intersect1d(np.intersect1d(store_a, store_b), store_c)
print(f"Customers in all stores: {common_all}")

# Customers in at least two stores
all_customers = np.concatenate([store_a, store_b, store_c])
unique_customers, counts = np.unique(all_customers, return_counts=True)
customers_multiple_stores = unique_customers[counts > 1]
print(f"Customers in multiple stores: {customers_multiple_stores}")

print("\n" + "="*60)
print("TOPIC 6: ADVANCED SORTING AND SEARCHING")
print("="*60)

print("""
NumPy provides advanced sorting and searching functions that go beyond basic sorting,
including different algorithms, indirect sorting, and efficient search operations.
""")

print("Example 6.1: Different sorting algorithms")
arr = np.random.randint(1, 100, 20)
print(f"Original array: {arr}")

# Different sorting algorithms
sorted_quicksort = np.sort(arr, kind='quicksort')
sorted_mergesort = np.sort(arr, kind='mergesort')
sorted_heapsort = np.sort(arr, kind='heapsort')

print(f"Sorted with different algorithms (all the same result):")
print(f"Quicksort: {sorted_quicksort[:5]}... (showing first 5)")
print(f"Mergesort: {sorted_mergesort[:5]}... (showing first 5)")
print(f"Heapsort:  {sorted_heapsort[:5]}... (showing first 5)")

print("\nExample 6.2: Indirect sorting with argsort")
# Get indices that would sort the array
indices = np.argsort(arr)
print(f"Original array: {arr}")
print(f"Indices that sort it: {indices}")
print(f"Sorted array using indices: {arr[indices]}")

print("\nExample 6.3: Sorting by multiple keys")
# Creating structured array for multi-key sorting
dtype = [('name', 'U10'), ('age', 'i4'), ('score', 'f4')]
students = np.array([
    ('Alice', 20, 85.5),
    ('Bob', 19, 90.0),
    ('Charlie', 20, 85.5),  # Same age and score as Alice
    ('Diana', 21, 88.0)
], dtype=dtype)

# Sort by age first, then by score
sorted_students = np.sort(students, order=['age', 'score'])
print("Students sorted by age, then score:")
for student in sorted_students:
    print(f"  {student['name']}: age {student['age']}, score {student['score']}")

print("\nExample 6.4: Using searchsorted for efficient insertion point finding")
# Sorted array
sorted_arr = np.array([10, 20, 30, 40, 50])

# Find where values should be inserted to maintain sort order
values_to_insert = [15, 25, 35, 45]
insert_positions = np.searchsorted(sorted_arr, values_to_insert)

print(f"Sorted array: {sorted_arr}")
print(f"Values to insert: {values_to_insert}")
print(f"Insert positions: {insert_positions}")

# Verify by inserting
for val, pos in zip(values_to_insert, insert_positions):
    new_arr = np.insert(sorted_arr, pos, val)
    print(f"Insert {val} at position {pos}: {new_arr}")

print("\n" + "="*60)
print("TOPIC 7: ADVANCED LINEAR ALGEBRA")
print("="*60)

print("""
NumPy's linear algebra capabilities extend far beyond basic matrix operations
to include decompositions, eigenvalues, and solving complex systems.
""")

print("Example 7.1: Matrix decompositions")
# Create a random matrix
A = np.random.rand(4, 4)
print(f"Original matrix A (4x4):\n{A}")

# SVD decomposition
U, s, Vt = np.linalg.svd(A)
print(f"\nSVD shapes - U: {U.shape}, s: {s.shape}, Vt: {Vt.shape}")

# Reconstruct original matrix
S = np.zeros(A.shape)
np.fill_diagonal(S, s)
A_reconstructed = U @ S @ Vt
reconstruction_error = np.linalg.norm(A - A_reconstructed)
print(f"Reconstruction error: {reconstruction_error:.10f}")

print("\nExample 7.2: Eigenvalues and eigenvectors")
# Create a symmetric matrix (for easier interpretation)
B = np.array([[4, 2], [2, 1]])
eigenvals, eigenvecs = np.linalg.eig(B)

print(f"Matrix B:\n{B}")
print(f"Eigenvalues: {eigenvals}")
print(f"Eigenvectors:\n{eigenvecs}")

# Verify: A*v = λ*v for each eigenvalue λ and eigenvector v
for i in range(len(eigenvals)):
    v = eigenvecs[:, i]
    Av = B @ v
    lambda_v = eigenvals[i] * v
    print(f"Verification for eig {i}: ||B*v - λ*v|| = {np.linalg.norm(Av - lambda_v):.10f}")

print("\nExample 7.3: Solving systems of linear equations")
# System: 3x + y = 9, x + 2y = 8
# Matrix form: A @ [x, y] = b
A_eq = np.array([[3, 1], [1, 2]])
b_eq = np.array([9, 8])
solution = np.linalg.solve(A_eq, b_eq)

print(f"System: 3x + y = 9, x + 2y = 8")
print(f"Matrix A:\n{A_eq}")
print(f"Vector b: {b_eq}")
print(f"Solution [x, y]: {solution}")

# Verify solution
verification = A_eq @ solution
print(f"Verification A*solution: {verification}")
print(f"Matches b? {np.allclose(verification, b_eq)}")

print("\n" + "="*60)
print("TOPIC 8: POLYNOMIAL OPERATIONS")
print("="*60)

print("""
NumPy provides comprehensive polynomial operations including representation,
fitting, evaluation, root finding, and calculus operations.
""")

print("Example 8.1: Using poly1d for polynomial representation")
# Create polynomial: 2x^3 - 4x^2 + 3x - 1
poly = np.poly1d([2, -4, 3, -1])  # Coefficients in descending order
print(f"Polynomial: {poly}")
print(f"Degree: {poly.order}")
print(f"Leading coefficient: {poly.coeffs[0]}")

# Evaluate at specific points
x_vals = [0, 1, 2]
y_vals = [poly(x) for x in x_vals]
print(f"Values at {x_vals}: {y_vals}")

print("\nExample 8.2: Polynomial fitting")
# Generate noisy data from a known polynomial
true_coeffs = [1, -2, 1, 0]  # x^3 - 2x^2 + x
true_poly = np.poly1d(true_coeffs)

x_data = np.linspace(-2, 3, 20)
y_true = true_poly(x_data)
y_noisy = y_true + 0.5 * np.random.normal(size=len(x_data))

# Fit a polynomial to the noisy data
fitted_coeffs = np.polyfit(x_data, y_noisy, 3)
fitted_poly = np.poly1d(fitted_coeffs)

print(f"True polynomial: {true_poly}")
print(f"Fitted polynomial: {fitted_poly}")
print(f"Coefficient errors: {np.abs(true_coeffs - fitted_coeffs)}")

print("\nExample 8.3: Polynomial root finding and calculus")
# Find roots of x^2 - 5x + 6 = (x-2)(x-3)
quadratic = np.poly1d([1, -5, 6])
roots = quadratic.roots
print(f"Quadratic: {quadratic}")
print(f"Roots: {roots}")

# Calculus operations
original_poly = np.poly1d([1, 0, -4, 0])  # x^3 - 4x
derivative = np.polyder(original_poly)    # 3x^2 - 4
integral = np.polyint(original_poly)      # (1/4)x^4 - 2x^2

print(f"\nOriginal: {original_poly}")
print(f"Derivative: {derivative}")
print(f"Integral: {integral}")

print("\n" + "="*60)
print("TOPIC 9: INTERPOLATION FUNCTIONS")
print("="*60)

print("""
Interpolation functions allow you to estimate values between known data points,
essential for data analysis and scientific computing.
""")

print("Example 9.1: Linear interpolation with interp")
# Define some known data points
x_known = np.array([0, 1, 2, 3, 4, 5])
y_known = np.array([0, 0.8, 0.9, 0.1, -0.8, -1.0])  # Some function values

# Interpolate at intermediate points
x_interp = np.linspace(0, 5, 50)
y_interp = np.interp(x_interp, x_known, y_known)

print(f"Known points: {len(x_known)}")
print(f"Interpolated points: {len(x_interp)}")

print("\nExample 9.2: Interpolation for function approximation")
# Interpolate sine function
x_sin = np.linspace(0, 2*np.pi, 10)  # Only 10 known points
y_sin = np.sin(x_sin)

x_dense = np.linspace(0, 2*np.pi, 100)  # 100 interpolated points
y_interp_sin = np.interp(x_dense, x_sin, y_sin)
y_true_sin = np.sin(x_dense)

# Calculate interpolation error
interpolation_error = np.abs(y_interp_sin - y_true_sin)
max_error = np.max(interpolation_error)
mean_error = np.mean(interpolation_error)

print(f"Sine interpolation results:")
print(f"Max error: {max_error:.6f}")
print(f"Mean error: {mean_error:.6f}")

print("\nExample 9.3: Practical application - filling missing data")
# Simulate time series with missing values (represented as NaN)
time_points = np.arange(0, 20, 0.5)
signal = 10 * np.sin(0.5 * time_points) + 5 * np.cos(0.2 * time_points)

# Remove some data points (create gaps)
missing_indices = [15, 16, 17, 35, 36, 37, 55, 56]  # Missing data indices
signal_gaps = signal.copy()
signal_gaps[missing_indices] = np.nan

# Create mask of valid points
valid_mask = ~np.isnan(signal_gaps)
x_valid = time_points[valid_mask]
y_valid = signal_gaps[valid_mask]

# Interpolate to fill gaps
y_filled = np.interp(time_points, x_valid, y_valid)

print(f"Original signal length: {len(signal)}")
print(f"Number of missing points: {len(missing_indices)}")
print(f"Mean absolute error in filled regions: {np.mean(np.abs(y_filled[missing_indices] - signal[missing_indices])):.4f}")

print("\n" + "="*60)
print("TOPIC 10: MEMORY MANAGEMENT")
print("="*60)

print("""
Efficient memory management is crucial for large-scale NumPy operations.
Understanding memory layout, views vs copies, and memory mapping can significantly
impact performance.
""")

print("Example 10.1: Understanding views vs copies")
original = np.arange(20, dtype=float).reshape(4, 5)
print(f"Original array:\n{original}")

# Create a view (shares memory)
view = original[::2, ::2]  # Every other row and column
print(f"\nView:\n{view}")

# Create a copy (independent memory)
copy = original[::2, ::2].copy()
print(f"\nCopy:\n{copy}")

# Modify the original array
original[0, 0] = 999.0

print(f"\nAfter modifying original[0,0] to 999:")
print(f"Original:\n{original}")
print(f"View (changed): {view[0, 0]}")      # Changed because it's a view
print(f"Copy (unchanged): {copy[0, 0]}")    # Unchanged because it's a copy

# Check memory sharing
print(f"\nShares memory with original? View: {np.shares_memory(original, view)}, Copy: {np.shares_memory(original, copy)}")

print("\nExample 10.2: Memory layout - C vs Fortran ordering")
# Create arrays with different memory layouts
size = (1000, 1000)

# C-ordered (row-major) - default
c_ordered = np.random.rand(*size)
print(f"C-ordered - C_CONTIGUOUS: {c_ordered.flags['C_CONTIGUOUS']}")
print(f"C-ordered - F_CONTIGUOUS: {c_ordered.flags['F_CONTIGUOUS']}")

# Fortran-ordered (column-major)
f_ordered = np.array(c_ordered, order='F')
print(f"F-ordered - C_CONTIGUOUS: {f_ordered.flags['C_CONTIGUOUS']}")
print(f"F-ordered - F_CONTIGUOUS: {f_ordered.flags['F_CONTIGUOUS']}")

# Performance comparison
import time

print("\nExample 10.3: Performance impact of memory layout")
# Large arrays for timing
size = (1000, 1000)
c_arr = np.random.rand(*size)
f_arr = np.array(c_arr, order='F')

# Time row operations (row-major access pattern)
start = time.time()
for i in range(100):  # Only first 100 rows to save time
    _ = np.sum(c_arr[i, :])  # Access each row
c_row_time = time.time() - start

start = time.time()
for i in range(100):
    _ = np.sum(f_arr[i, :])  # Access each row in F-ordered array
f_row_time = time.time() - start

# Time column operations (column-major access pattern)
start = time.time()
for j in range(100):  # Only first 100 columns
    _ = np.sum(c_arr[:, j])  # Access each column
c_col_time = time.time() - start

start = time.time()
for j in range(100):
    _ = np.sum(f_arr[:, j])  # Access each column in F-ordered array
f_col_time = time.time() - start

print(f"Row operations:")
print(f"  C-ordered array: {c_row_time:.4f}s")
print(f"  F-ordered array: {f_row_time:.4f}s")
print(f"Column operations:")
print(f"  C-ordered array: {c_col_time:.4f}s")
print(f"  F-ordered array: {f_col_time:.4f}s")
print(f"Note: C-ordered is faster for row access, F-ordered for column access")

print("\nExample 10.4: Memory mapping for large files")
# Create a large array and save it
large_array = np.random.rand(5000, 5000)
np.save('temp_large_array.npy', large_array)

# Memory map to access without loading entirely into memory
mem_mapped = np.load('temp_large_array.npy', mmap_mode='r')
print(f"Memory-mapped array shape: {mem_mapped.shape}")
print(f"Memory-mapped array type: {type(mem_mapped)}")
print(f"Memory usage is much more efficient for large arrays")

# Clean up temporary file
import os
if os.path.exists('temp_large_array.npy'):
    os.remove('temp_large_array.npy')

print("\n" + "="*80)
print("SUMMARY")
print("="*80)
print("""
This lecture covered advanced NumPy topics essential for scientific computing:

1. STRUCTURED ARRAYS: Handle heterogeneous data with named fields
2. MASKED ARRAYS: Manage missing/invalid data efficiently
3. STRIDE MANIPULATION: Optimize memory access for advanced operations
4. FFT OPERATIONS: Analyze signals in frequency domain
5. SET OPERATIONS: Work with unique values and array relationships
6. ADVANCED SORTING: Multiple algorithms and multi-key sorting
7. LINEAR ALGEBRA: Matrix decompositions and advanced operations
8. POLYNOMIALS: Fitting, evaluation, and calculus operations
9. INTERPOLATION: Estimate values between known points
10. MEMORY MANAGEMENT: Optimize performance through proper memory usage

These advanced features enable efficient handling of complex data structures,
sophisticated mathematical operations, and performance optimization in scientific
computing applications.
""")

print("\nFor more information on any of these topics, consult the NumPy documentation.")