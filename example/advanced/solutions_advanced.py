"""
Advanced NumPy Exam - Solutions
===============================

This file contains solutions to the advanced NumPy exam questions.
Each solution corresponds to the questions in exam_advanced.py
"""

import numpy as np
import numpy.ma as ma
from numpy.lib.stride_tricks import as_strided


# =============================================================================
# TOPIC 1: STRUCTURED ARRAYS AND RECORD ARRAYS - SOLUTIONS
# =============================================================================

print("="*60)
print("TOPIC 1: STRUCTURED ARRAYS AND RECORD ARRAYS - SOLUTIONS")
print("="*60)

# EASY
print("\n--- EASY ---")
print("Solution 1.1:")
dtype = np.dtype([('name', 'U10'), ('age', 'i4'), ('weight', 'f8')])
structured_arr = np.array([('Alice', 25, 65.5), ('Bob', 30, 80.2), ('Charlie', 22, 70.0)], dtype=dtype)
print(f"Structured array:\n{structured_arr}")

print("\nSolution 1.2:")
print(f"Ages: {structured_arr['age']}")

print("\nSolution 1.3:")
point_dtype = np.dtype([('x', 'f8'), ('y', 'f8')])
points = np.array([(1.0, 2.0), (3.5, 4.2), (0.5, 1.8), (7.1, 9.3)], dtype=point_dtype)
print(f"Points: {points}")

# MEDIUM
print("\n--- MEDIUM ---")
print("Solution 1.4:")
student_dtype = np.dtype([('name', 'U10'), ('grade', 'i4'), ('pass', 'bool')])
students = np.array([('Alice', 85, True), ('Bob', 42, False), ('Charlie', 90, True), ('Diana', 67, True)], dtype=student_dtype)
avg_grade = np.mean(students['grade'])
print(f"Students: {students}")
print(f"Average grade: {avg_grade}")

print("\nSolution 1.5:")
sorted_students = np.sort(students, order='age')
print(f"Students sorted by age: {sorted_students}")

# HARD
print("\n--- HARD ---")
print("Solution 1.6:")
matrix_dtype = np.dtype([('value', 'f4'), ('processed', 'bool')])
matrix_struct = np.zeros((3, 3), dtype=matrix_dtype)
matrix_struct['value'] = np.arange(9).reshape(3, 3)
matrix_struct['processed'] = False
print(f"Matrix structure:\n{matrix_struct}")
print(f"Values:\n{matrix_struct['value']}")
print(f"Processed:\n{matrix_struct['processed']}")


# =============================================================================
# TOPIC 2: MASKED ARRAYS - SOLUTIONS
# =============================================================================

print("\n\n" + "="*60)
print("TOPIC 2: MASKED ARRAYS - SOLUTIONS")
print("="*60)

# EASY
print("\n--- EASY ---")
print("Solution 2.1:")
data = [1, 2, 3, 4, 5, 6, 7, 8, 9]
mask = [False, False, True, False, False, True, False, False, False]  # Masking 3 and 6
masked_arr = ma.masked_array(data, mask=mask)
print(f"Masked array: {masked_arr}")

print("\nSolution 2.2:")
mean_val = masked_arr.mean()
print(f"Mean (ignoring masked): {mean_val}")

print("\nSolution 2.3:")
arr = np.array([-2, -1, 0, 1, 2, 3, -5])
mask = arr < 0
masked_from_negative = ma.masked_array(arr, mask=mask)
print(f"Original array: {arr}")
print(f"Masked array (negatives masked): {masked_from_negative}")

# MEDIUM
print("\n--- MEDIUM ---")
print("Solution 2.4:")
arr = np.array([5, 15, 25, 35, 45, 55, 65, 75, 85, 95, 105])
mask = (arr < 10) | (arr > 90)
masked_range = ma.masked_array(arr, mask=mask)
median = ma.median(masked_range)
print(f"Original array: {arr}")
print(f"Masked array (out of [10,90]): {masked_range}")
print(f"Median of valid values: {median}")

print("\nSolution 2.5:")
replaced = masked_arr.filled(fill_value=-999)
print(f"Masked array filled with -999: {replaced}")

# HARD
print("\n--- HARD ---")
print("Solution 2.6:")
def calc_stats_no_nan_inf(arr):
    # Create a mask for NaN and infinity
    nan_mask = np.isnan(arr)
    inf_mask = np.isinf(arr)
    combined_mask = nan_mask | inf_mask
    
    # Create masked array
    masked = ma.masked_array(arr, mask=combined_mask)
    
    # Calculate statistics ignoring masked values
    mean = ma.mean(masked)
    std = ma.std(masked)
    min_val = ma.min(masked)
    max_val = ma.max(masked)
    
    return {
        'mean': mean,
        'std': std,
        'min': min_val,
        'max': max_val,
        'valid_count': ma.count(masked)
    }

# Example with NaN and infinity
test_arr = np.array([1.0, 2.0, np.nan, 4.0, np.inf, 6.0, -np.inf, 8.0])
stats = calc_stats_no_nan_inf(test_arr)
print(f"Array with NaN/inf: {test_arr}")
print(f"Statistics: {stats}")


# =============================================================================
# TOPIC 3: STRIDE MANIPULATION - SOLUTIONS
# =============================================================================

print("\n\n" + "="*60)
print("TOPIC 3: STRIDE MANIPULATION - SOLUTIONS")
print("="*60)

# EASY
print("\n--- EASY ---")
print("Solution 3.1:")
arr = np.arange(9).reshape(3,3)
print(f"Array:\n{arr}")
print(f"Strides: {arr.strides}")

print("\nSolution 3.2:")
print("Array strides represent the number of bytes to step in each dimension when traversing the array. For example, if strides are (24, 8) for a 32-bit float array, you step 24 bytes to move to the next row and 8 bytes to move to the next column.")

print("\nSolution 3.3:")
arr_2x2 = np.array([[1, 2], [3, 4]], dtype=np.float64)
print(f"Array:\n{arr_2x2}")
print(f"Strides in bytes: {arr_2x2.strides}")

# MEDIUM
print("\n--- MEDIUM ---")
print("Solution 3.4:")
original = np.arange(10, dtype=np.float64)
strided_view = original[::2]
print(f"Original array: {original}")
print(f"Every other element: {strided_view}")
print(f"Original strides: {original.strides}")
print(f"View strides: {strided_view.strides}")
print("Note: The view's stride is doubled because it jumps 2 elements each time.")

print("\nSolution 3.5:")
arr_1d = np.arange(10)
window_size = 3
shape = (len(arr_1d) - window_size + 1, window_size)
strides = (arr_1d.strides[0], arr_1d.strides[0])
windows = as_strided(arr_1d, shape=shape, strides=strides)
print(f"Original 1D array: {arr_1d}")
print(f"Windows:\n{windows}")

# HARD
print("\n--- HARD ---")
print("Solution 3.6:")
def moving_average_strided(arr, window_size):
    # Use stride tricks to create sliding windows
    if window_size > len(arr):
        raise ValueError("Window size must be smaller than array length")
    
    shape = (len(arr) - window_size + 1, window_size)
    strides = (arr.strides[0], arr.strides[0])
    windows = as_strided(arr, shape=shape, strides=strides)
    
    # Calculate average for each window
    return np.mean(windows, axis=1)

data = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
ma_result = moving_average_strided(data, 3)
print(f"Original data: {data}")
print(f"Moving average (window=3): {ma_result}")


# =============================================================================
# TOPIC 4: FAST FOURIER TRANSFORM (FFT) - SOLUTIONS
# =============================================================================

print("\n\n" + "="*60)
print("TOPIC 4: FAST FOURIER TRANSFORM (FFT) - SOLUTIONS")
print("="*60)

# EASY
print("\n--- EASY ---")
print("Solution 4.1:")
t = np.linspace(0, 1, 128, endpoint=False)  # Time vector
signal = np.sin(2 * np.pi * 5 * t)  # 5 Hz sine wave
fft_result = np.fft.fft(signal)
print(f"Original signal shape: {signal.shape}")
print(f"FFT result shape: {fft_result.shape}")

print("\nSolution 4.2:")
t = np.linspace(0, 1, 128, endpoint=False)
signal = np.sin(2 * np.pi * 5 * t) + 0.5 * np.sin(2 * np.pi * 10 * t)  # Sum of sine waves
fft_result = np.fft.fft(signal)
print(f"Signal with 2 frequencies")
print(f"FFT computed successfully")

print("\nSolution 4.3:")
original = np.array([1.0, 2.0, 3.0, 4.0])
fft_result = np.fft.fft(original)
ifft_result = np.fft.ifft(fft_result)
print(f"Original: {original}")
print(f"Reconstructed: {ifft_result.real}")  # Take real part to avoid tiny imaginary components
print(f"Close to original? {np.allclose(original, ifft_result.real)}")

# MEDIUM
print("\n--- MEDIUM ---")
print("Solution 4.4:")
t = np.linspace(0, 1, 1024, endpoint=False)
signal = (np.sin(2 * np.pi * 50 * t) + 
          0.5 * np.sin(2 * np.pi * 120 * t) + 
          2 * np.random.random(t.shape))  # Signal + noise
fft_result = np.fft.fft(signal)
magnitudes = np.abs(fft_result)
frequencies = np.fft.fftfreq(len(t), t[1] - t[0])

# Find dominant frequencies (highest magnitude peaks)
dominant_freq_indices = np.argpartition(magnitudes, -5)[-5:]  # Top 5
dominant_frequencies = frequencies[dominant_freq_indices]
print(f"Top 5 dominant frequencies: {dominant_frequencies}")

print("\nSolution 4.5:")
image_like = np.random.rand(8, 8)
fft_2d = np.fft.fft2(image_like)
print(f"2D FFT of random array completed")
print(f"Original shape: {image_like.shape}, FFT shape: {fft_2d.shape}")

# HARD
print("\n--- HARD ---")
print("Solution 4.6:")
def filter_signal_frequencies(signal, low_freq, high_freq, sample_rate):
    """
    Filter a signal to keep only frequencies in [low_freq, high_freq]
    """
    # Compute FFT
    fft_signal = np.fft.fft(signal)
    frequencies = np.fft.fftfreq(len(signal), 1/sample_rate)
    
    # Create mask for frequencies to keep
    mask = (np.abs(frequencies) >= low_freq) & (np.abs(frequencies) <= high_freq)
    
    # Apply mask (zero out unwanted frequencies)
    filtered_fft = fft_signal * mask
    
    # Inverse FFT
    filtered_signal = np.fft.ifft(filtered_fft)
    
    return filtered_signal.real  # Return real part

# Example: Filter out low frequencies from a signal
t = np.linspace(0, 1, 512, endpoint=False)
sample_signal = (np.sin(2 * np.pi * 5 * t) +    # Low freq (will be filtered out)
                 np.sin(2 * np.pi * 50 * t) +   # Higher freq (should remain)
                 np.sin(2 * np.pi * 120 * t))   # High freq (should remain)

filtered = filter_signal_frequencies(sample_signal, 20, 200, len(t))  # Keep 20-200 Hz
print("Frequency filtering completed")


# =============================================================================
# TOPIC 5: SET OPERATIONS - SOLUTIONS
# =============================================================================

print("\n\n" + "="*60)
print("TOPIC 5: SET OPERATIONS - SOLUTIONS")
print("="*60)

# EASY
print("\n--- EASY ---")
print("Solution 5.1:")
arr_with_dups = np.array([1, 2, 2, 3, 4, 4, 5, 1])
unique_vals = np.unique(arr_with_dups)
print(f"Array with duplicates: {arr_with_dups}")
print(f"Unique values: {unique_vals}")

print("\nSolution 5.2:")
arr1 = np.array([1, 2, 3, 4, 5])
arr2 = np.array([3, 4, 5, 6, 7])
intersection = np.intersect1d(arr1, arr2)
print(f"Arrays: {arr1} and {arr2}")
print(f"Intersection: {intersection}")

print("\nSolution 5.3:")
diff = np.setdiff1d(arr1, arr2)
print(f"Elements in arr1 but not in arr2: {diff}")

# MEDIUM
print("\n--- MEDIUM ---")
print("Solution 5.4:")
arr1 = np.array([1, 2, 3, 4, 5])
arr2 = np.array([2, 4, 6, 8])
membership = np.isin(arr1, arr2)
print(f"Elements of {arr1} in {arr2}: {membership}")
print(f"Values in arr1 that are also in arr2: {arr1[membership]}")

print("\nSolution 5.5:")
arr1 = np.array([1, 2, 3, 4])
arr2 = np.array([3, 4, 5, 6])
arr3 = np.array([5, 6, 7, 8])
union = np.unique(np.concatenate([arr1, arr2, arr3]))
print(f"Union of three arrays: {union}")

# HARD
print("\n--- HARD ---")
print("Solution 5.6:")
def find_common_elements(array_list):
    """Find common elements across a list of arrays"""
    if not array_list:
        return np.array([])
    
    common = array_list[0]
    for arr in array_list[1:]:
        common = np.intersect1d(common, arr)
    
    return common

# Test with example arrays
arrays = [np.array([1, 2, 3, 4, 5]), 
          np.array([2, 3, 4, 5, 6]), 
          np.array([3, 4, 5, 6, 7]), 
          np.array([4, 5, 8, 9])]
common_elements = find_common_elements(arrays)
print(f"Arrays: {arrays}")
print(f"Common elements: {common_elements}")


# =============================================================================
# TOPIC 6: SORTING AND SEARCHING ADVANCED - SOLUTIONS
# =============================================================================

print("\n\n" + "="*60)
print("TOPIC 6: SORTING AND SEARCHING ADVANCED - SOLUTIONS")
print("="*60)

# EASY
print("\n--- EASY ---")
print("Solution 6.1:")
arr = np.array([64, 34, 25, 12, 22, 11, 90])
sorted_indices = np.argsort(arr)
print(f"Original array: {arr}")
print(f"Indices that sort the array: {sorted_indices}")
print(f"Sorted array using indices: {arr[sorted_indices]}")

print("\nSolution 6.2:")
arr = np.array([64, 34, 25, 12, 95, 11, 90])
max_idx = np.argmax(arr)
print(f"Array: {arr}")
print(f"Index of max value: {max_idx}, Max value: {arr[max_idx]}")

print("\nSolution 6.3:")
sorted_arr = np.array([10, 20, 30, 40, 50])
insert_pos = np.searchsorted(sorted_arr, 25)
print(f"Sorted array: {sorted_arr}")
print(f"Insert position for 25: {insert_pos}")

# MEDIUM
print("\n--- MEDIUM ---")
print("Solution 6.4:")
arr_2d = np.array([[3, 2, 1], [1, 5, 4], [2, 1, 3]])
sorted_indices = np.argsort(arr_2d[:, 0])  # Sort by first column
sorted_by_first_col = arr_2d[sorted_indices]
print(f"2D array:\n{arr_2d}")
print(f"Sorted by first column:\n{sorted_by_first_col}")

print("\nSolution 6.5:")
arr = np.random.randint(1, 100, 15)
k = 5
k_smallest_indices = np.argpartition(arr, k-1)[:k]
k_smallest = np.sort(arr[k_smallest_indices])
print(f"Array: {arr}")
print(f"K ({k}) smallest elements: {k_smallest}")

# HARD
print("\n--- HARD ---")
print("Solution 6.6:")
def row_medians(arr_2d):
    """Find median of each row in a 2D array"""
    sorted_rows = np.sort(arr_2d, axis=1)
    n_cols = sorted_rows.shape[1]
    if n_cols % 2 == 1:
        # Odd number of columns
        median_indices = n_cols // 2
        medians = sorted_rows[:, median_indices]
    else:
        # Even number of columns
        median_indices1, median_indices2 = n_cols // 2 - 1, n_cols // 2
        medians = (sorted_rows[:, median_indices1] + sorted_rows[:, median_indices2]) / 2
    
    return medians

test_2d = np.random.randint(1, 50, (4, 5))
medians = row_medians(test_2d)
print(f"2D array:\n{test_2d}")
print(f"Row medians: {medians}")

# Also verify with np.median
np_medians = np.median(test_2d, axis=1)
print(f"Verification with np.median: {np_medians}")
print(f"Results match: {np.allclose(medians, np_medians)}")


# =============================================================================
# TOPIC 7: LINEAR ALGEBRA ADVANCED - SOLUTIONS
# =============================================================================

print("\n\n" + "="*60)
print("TOPIC 7: LINEAR ALGEBRA ADVANCED - SOLUTIONS")
print("="*60)

# EASY
print("\n--- EASY ---")
print("Solution 7.1:")
matrix = np.array([[4, 2], [1, 3]])
eigenvals, eigenvecs = np.linalg.eig(matrix)
print(f"Matrix:\n{matrix}")
print(f"Eigenvalues: {eigenvals}")
print(f"Eigenvectors:\n{eigenvecs}")

print("\nSolution 7.2:")
matrix = np.random.rand(3, 3)
U, s, Vt = np.linalg.svd(matrix)
print(f"3x3 matrix SVD computed")
print(f"U shape: {U.shape}, s shape: {s.shape}, Vt shape: {Vt.shape}")

print("\nSolution 7.3:")
matrix = np.random.rand(4, 4)
det = np.linalg.det(matrix)
print(f"4x4 matrix determinant: {det}")

# MEDIUM
print("\n--- MEDIUM ---")
print("Solution 7.4:")
A = np.array([[3, 1], [1, 2]])  # Coefficient matrix
b = np.array([9, 8])            # Constants
solution = np.linalg.solve(A, b)
print(f"System Ax=b: A={A}, b={b}")
print(f"Solution x: {solution}")
# Verify: A @ x should equal b
verification = A @ solution
print(f"Verification (A @ x): {verification}, matches b: {np.allclose(verification, b)}")

print("\nSolution 7.5:")
matrix = np.random.rand(4, 3)
rank = np.linalg.matrix_rank(matrix)
print(f"4x3 matrix:\n{matrix}")
print(f"Matrix rank: {rank}")

# HARD
print("\n--- HARD ---")
print("Solution 7.6:")
def solve_with_qr(A, b):
    """Solve Ax = b using QR decomposition"""
    Q, R = np.linalg.qr(A)
    
    # Since A = QR, we have QRx = b
    # So Rx = Q^T b
    # Solve this using back substitution
    Qt_b = Q.T @ b
    x = np.linalg.solve(R, Qt_b)  # R is upper triangular
    
    return x

# Test the function
A_test = np.array([[4, 2, 1], [3, 1, 2], [1, 3, 2]], dtype=float)
b_test = np.array([11, 10, 9], dtype=float)
solution_qr = solve_with_qr(A_test, b_test)
print(f"QR decomposition solution: {solution_qr}")

# Verify against direct solution
direct_solution = np.linalg.solve(A_test, b_test)
print(f"Direct solution: {direct_solution}")
print(f"Solutions match: {np.allclose(solution_qr, direct_solution)}")


# =============================================================================
# TOPIC 8: POLYNOMIAL OPERATIONS - SOLUTIONS
# =============================================================================

print("\n\n" + "="*60)
print("TOPIC 8: POLYNOMIAL OPERATIONS - SOLUTIONS")
print("="*60)

# EASY
print("\n--- EASY ---")
print("Solution 8.1:")
poly = np.poly1d([1, 0, -4])  # x^2 - 4
result = poly(3)
print(f"Polynomial: {poly}")
print(f"Value at x=3: {result}")

print("\nSolution 8.2:")
coeffs = [1, -5, 6]  # x^2 - 5x + 6
roots = np.roots(coeffs)
print(f"Coefficients: {coeffs}")
print(f"Roots: {roots}")

print("\nSolution 8.3:")
poly1 = np.poly1d([1, 2, 1])  # x^2 + 2x + 1
poly2 = np.poly1d([1, -1])    # x - 1
sum_poly = poly1 + poly2
print(f"Polynomial 1: {poly1}")
print(f"Polynomial 2: {poly2}")
print(f"Sum: {sum_poly}")

# MEDIUM
print("\n--- MEDIUM ---")
print("Solution 8.4:")
x_data = np.linspace(0, 4, 10)
y_data = x_data**3 - 2*x_data**2 + x_data + 1  # Some cubic polynomial
coefficients = np.polyfit(x_data, y_data, 3)  # Fit degree 3 polynomial
print(f"Fitted polynomial coefficients: {coefficients}")
fitted_poly = np.poly1d(coefficients)
print(f"Fitted polynomial: {fitted_poly}")

print("\nSolution 8.5:")
poly = np.poly1d([1, 0, -4, 0])  # x^3 - 4x
derivative = np.polyder(poly)
print(f"Original polynomial: {poly}")
print(f"Derivative: {derivative}")

# HARD
print("\n--- HARD ---")
print("Solution 8.6:")
def polynomial_interpolation(x_data, y_data, x_new):
    """Fit polynomial to data and evaluate at new points"""
    # Find the degree (one less than number of points for unique solution)
    degree = min(len(x_data) - 1, 10)  # Cap degree to avoid overfitting
    coeffs = np.polyfit(x_data, y_data, degree)
    poly = np.poly1d(coeffs)
    y_new = poly(x_new)
    
    # Calculate R-squared for accuracy assessment
    y_fit = poly(x_data)
    ss_res = np.sum((y_data - y_fit) ** 2)
    ss_tot = np.sum((y_data - np.mean(y_data)) ** 2)
    r_squared = 1 - (ss_res / ss_tot)
    
    return y_new, r_squared, poly

# Test with a known function
x_orig = np.linspace(0, 2*np.pi, 20)
y_orig = np.sin(x_orig)
x_new = np.linspace(0, 2*np.pi, 50)
y_interpolated, r2, fitted_polynomial = polynomial_interpolation(x_orig, y_orig, x_new)

print(f"Original function: sin(x)")
print(f"R-squared of fit: {r2}")
print(f"Example interpolation: sin(1.5) approx: {fitted_polynomial(1.5)}, actual: {np.sin(1.5)}")


# =============================================================================
# TOPIC 9: INTERPOLATION FUNCTIONS - SOLUTIONS
# =============================================================================

print("\n\n" + "="*60)
print("TOPIC 9: INTERPOLATION FUNCTIONS - SOLUTIONS")
print("="*60)

# EASY
print("\n--- EASY ---")
print("Solution 9.1:")
x_known = [0, 1, 2, 3, 4]
y_known = [0, 1, 4, 9, 16]  # x^2
x_interp = [0.5, 1.5, 2.5, 3.5]
y_interp = np.interp(x_interp, x_known, y_known)
print(f"Known points: x={x_known}, y={y_known}")
print(f"Interpolated: x={x_interp}, y={y_interp}")

print("\nSolution 9.2:")
sample_points = np.linspace(0, 10, 50)
print(f"50 evenly spaced points between 0 and 10: {sample_points[:5]}...{sample_points[-5:]}")

print("\nSolution 9.3:")
x_data = [0, 2]
y_data = [0, 4]  # y = x^2
interp_point = np.interp(1.0, x_data, y_data)
print(f"Interpolating at x=1 between (0,0) and (2,4): y={interp_point}")

# MEDIUM
print("\n--- MEDIUM ---")
print("Solution 9.4:")
x_sine = np.linspace(0, 2*np.pi, 20)  # 20 known points
y_sine = np.sin(x_sine)
x_interp_sine = np.linspace(0, 2*np.pi, 100)  # 100 interpolation points
y_interp_sine = np.interp(x_interp_sine, x_sine, y_sine)

# Calculate error at a few points
test_points = np.array([np.pi/4, np.pi/2, 3*np.pi/4])
true_values = np.sin(test_points)
interp_values = np.interp(test_points, x_sine, y_sine)
errors = np.abs(true_values - interp_values)
print(f"Max interpolation error: {np.max(errors):.4f}")

print("\nSolution 9.5:")
original = np.array([1, 2, 3, 4, 5])
new_x = np.linspace(0, 4, 9)  # Double the number of points
upsampled = np.interp(new_x, np.arange(len(original)), original)
print(f"Original: {original}")
print(f"Upsampled: {upsampled}")

# HARD
print("\n--- HARD ---")
print("Solution 9.6:")
def piecewise_linear_interp_accuracy(func, x_range, n_samples, n_interps):
    """Approximate function using piecewise linear interpolation and evaluate accuracy"""
    # Sample the function at n_samples points
    x_sample = np.linspace(x_range[0], x_range[1], n_samples)
    y_sample = func(x_sample)
    
    # Interpolate at more points for evaluation
    x_interp = np.linspace(x_range[0], x_range[1], n_interps)
    y_interp = np.interp(x_interp, x_sample, y_sample)
    
    # Calculate true values and errors
    y_true = func(x_interp)
    errors = np.abs(y_true - y_interp)
    
    # Metrics
    max_error = np.max(errors)
    mean_error = np.mean(errors)
    r_squared = 1 - np.sum(errors**2) / np.sum((y_true - np.mean(y_true))**2)
    
    return {
        'max_error': max_error,
        'mean_error': mean_error,
        'r_squared': r_squared,
        'x_interp': x_interp,
        'y_interp': y_interp,
        'y_true': y_true
    }

# Test with a non-linear function
def test_func(x):
    return np.sin(x) * np.exp(-x/5)

results = piecewise_linear_interp_accuracy(test_func, [0, 10], 15, 100)
print(f"Accuracy metrics for sin(x)*exp(-x/5):")
print(f"Max error: {results['max_error']:.6f}")
print(f"Mean error: {results['mean_error']:.6f}")
print(f"R-squared: {results['r_squared']:.6f}")


# =============================================================================
# TOPIC 10: MEMORY MANAGEMENT - SOLUTIONS
# =============================================================================

print("\n\n" + "="*60)
print("TOPIC 10: MEMORY MANAGEMENT - SOLUTIONS")
print("="*60)

# EASY
print("\n--- EASY ---")
print("Solution 10.1:")
arr = np.random.rand(100, 100)
is_c_contiguous = arr.flags['C_CONTIGUOUS']
print(f"Is array C-contiguous? {is_c_contiguous}")

print("\nSolution 10.2:")
original = np.arange(12).reshape(3, 4)
view = original[::2, ::2]  # Create a view
shares_memory = np.shares_memory(original, view)
print(f"Original array:\n{original}")
print(f"View of every other element:\n{view}")
print(f"Do they share memory? {shares_memory}")

print("\nSolution 10.3:")
arr1 = np.random.rand(1000)
arr2 = np.random.rand(2000)
print(f"Array 1 size: {arr1.nbytes} bytes")
print(f"Array 2 size: {arr2.nbytes} bytes")
print(f"Array 2 is {arr2.nbytes / arr1.nbytes:.1f}x larger than Array 1")

# MEDIUM
print("\n--- MEDIUM ---")
print("Solution 10.4:")
original = np.random.rand(5, 5)
c_ordered = np.array(original, order='C')
f_ordered = np.array(original, order='F')
print(f"Original is C contiguous: {original.flags['C_CONTIGUOUS']}")
print(f"Original is F contiguous: {original.flags['F_CONTIGUOUS']}")
print(f"C-ordered copy is C contiguous: {c_ordered.flags['C_CONTIGUOUS']}")
print(f"F-ordered copy is F contiguous: {f_ordered.flags['F_CONTIGUOUS']}")

print("\nSolution 10.5:")
print("C order (row-major): Elements in the same row are stored contiguously in memory.")
print("Fortran order (column-major): Elements in the same column are stored contiguously in memory.")
print("This affects performance based on access patterns - C order is optimized for row access, F order for column access.")

# HARD
print("\n--- HARD ---")
print("Solution 10.6:")
import time

# Create large arrays with different memory layouts
size = (2000, 2000)
c_array = np.random.rand(*size)  # C-contiguous by default
f_array = np.array(c_array, order='F')  # Convert to Fortran-contiguous

# Time row operations (each row)
start_time = time.time()
for i in range(100):  # Only test first 100 rows to save time
    _ = np.sum(c_array[i, :])
c_row_time = time.time() - start_time

start_time = time.time()
for i in range(100):
    _ = np.sum(f_array[i, :])
f_row_time = time.time() - start_time

# Time column operations (each column)
start_time = time.time()
for j in range(100):
    _ = np.sum(c_array[:, j])
c_col_time = time.time() - start_time

start_time = time.time()
for j in range(100):
    _ = np.sum(f_array[:, j])
f_col_time = time.time() - start_time

print(f"Time for row operations:")
print(f"  C-ordered array: {c_row_time:.4f}s")
print(f"  F-ordered array: {f_row_time:.4f}s")
print(f"Time for column operations:")
print(f"  C-ordered array: {c_col_time:.4f}s")
print(f"  F-ordered array: {f_col_time:.4f}s")
print(f"Conclusion: C-ordered arrays are faster for row operations, F-ordered for column operations")