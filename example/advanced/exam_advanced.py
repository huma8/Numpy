"""
Advanced NumPy Exam
===================

This exam covers advanced NumPy topics not included in the basic learning project.
Each topic has easy, medium, and hard questions in that order.
"""

import numpy as np


# =============================================================================
# TOPIC 1: STRUCTURED ARRAYS AND RECORD ARRAYS
# =============================================================================

print("="*60)
print("TOPIC 1: STRUCTURED ARRAYS AND RECORD ARRAYS")
print("="*60)

# EASY
print("\n--- EASY ---")
print("Question 1.1: Create a structured array with fields 'name' (string, length 10), 'age' (int32), and 'weight' (float64) for 3 people.")
# Hint: Use np.dtype with field specifications

print("\nQuestion 1.2: Access the 'age' field of your structured array.")
# Hint: Use dot notation like array.field_name

print("\nQuestion 1.3: Create a structured array with 'x' and 'y' coordinates (both float64) for 4 points.")
# Hint: Define the dtype first, then create the array

# MEDIUM
print("\n--- MEDIUM ---")
print("\nQuestion 1.4: Create a structured array of students with 'name', 'grade' (0-100), and 'pass' (boolean) fields. Calculate the average grade.")
# Hint: You can use np.mean on the grade field

print("\nQuestion 1.5: Sort a structured array by one of its fields (e.g., by age).")
# Hint: Use np.sort() with the 'order' parameter

# HARD
print("\n--- HARD ---")
print("\nQuestion 1.6: Create a structured array that represents a 2D matrix where each element is a record with fields 'value' and 'processed' (boolean).")
# Hint: Define a nested structure dtype


# =============================================================================
# TOPIC 2: MASKED ARRAYS
# =============================================================================

print("\n\n" + "="*60)
print("TOPIC 2: MASKED ARRAYS")
print("="*60)

# EASY
print("\n--- EASY ---")
print("Question 2.1: Create a masked array with some values masked as invalid.")
# Hint: Use numpy.ma module and numpy.ma.masked_array

print("\nQuestion 2.2: Perform a simple arithmetic operation (e.g., mean) on a masked array with some masked values.")
# Hint: Notice how masked values are ignored

print("\nQuestion 2.3: Create a mask for values less than 0 in an array, then apply it to create a masked array.")
# Hint: Create a boolean array for the mask

# MEDIUM
print("\n--- MEDIUM ---")
print("\nQuestion 2.4: Create a masked array where all values outside the range [10, 90] are masked, then compute the median.")
# Hint: Use np.ma.masked_outside or create your own boolean mask

print("\nQuestion 2.5: Replace masked values in an array with a specific value (e.g., -999).")
# Hint: Use filled() method

# HARD
print("\n--- HARD ---")
print("\nQuestion 2.6: Create a function that takes a regular array, masks all NaN and infinite values, and computes statistics ignoring these values.")
# Hint: Use np.isnan, np.isinf, and masked arrays together


# =============================================================================
# TOPIC 3: STRIDE MANIPULATION
# =============================================================================

print("\n\n" + "="*60)
print("TOPIC 3: STRIDE MANIPULATION")
print("="*60)

# EASY
print("\n--- EASY ---")
print("Question 3.1: Print the strides of a simple 3x3 array created with np.arange(9).reshape(3,3).")
# Hint: Use .strides attribute

print("\nQuestion 3.2: Explain what array strides represent in terms of memory layout.")
# Hint: Strides tell you how many bytes to jump between elements

print("\nQuestion 3.3: Create a 2x2 array and print its strides in bytes.")
# Hint: Use .strides attribute to see byte steps

# MEDIUM
print("\n--- MEDIUM ---")
print("\nQuestion 3.4: Create a view of an array that skips every other element using slice notation and describe how the strides change.")
# Hint: Use [::2] slicing and check strides

print("\nQuestion 3.5: Use numpy.lib.stride_tricks.as_strided to extract a sliding window from a 1D array.")
# Hint: You need to calculate the new shape and strides

# HARD
print("\n--- HARD ---")
print("\nQuestion 3.6: Implement a function that uses stride tricks to compute a moving average of a given window size.")
# Hint: Use as_strided to create overlapping windows


# =============================================================================
# TOPIC 4: FAST FOURIER TRANSFORM (FFT)
# =============================================================================

print("\n\n" + "="*60)
print("TOPIC 4: FAST FOURIER TRANSFORM (FFT)")
print("="*60)

# EASY
print("\n--- EASY ---")
print("Question 4.1: Perform a 1D FFT on a simple sine wave array.")
# Hint: Use np.fft.fft() on a sine wave

print("\nQuestion 4.2: Create a simple signal (sum of sine waves) and compute its FFT.")
# Hint: Combine multiple np.sin() functions

print("\nQuestion 4.3: Apply inverse FFT to an array and verify it returns the original data.")
# Hint: Use np.fft.ifft() after np.fft.fft()

# MEDIUM
print("\n--- MEDIUM ---")
print("\nQuestion 4.4: Use FFT to identify the dominant frequencies in a noisy signal.")
# Hint: Look for peaks in the magnitude of the FFT output

print("\nQuestion 4.5: Perform a 2D FFT on an image-like 2D array.")
# Hint: Use np.fft.fft2() for 2D data

# HARD
print("\n--- HARD ---")
print("\nQuestion 4.6: Create a function that filters out specific frequency components from a signal using FFT.")
# Hint: Set unwanted frequency components to zero in the frequency domain


# =============================================================================
# TOPIC 5: SET OPERATIONS
# =============================================================================

print("\n\n" + "="*60)
print("TOPIC 5: SET OPERATIONS")
print("="*60)

# EASY
print("\n--- EASY ---")
print("Question 5.1: Find unique elements in an array with duplicates.")
# Hint: Use np.unique()

print("\nQuestion 5.2: Find the intersection of two arrays.")
# Hint: Use np.intersect1d()

print("\nQuestion 5.3: Find elements in one array that are not in another array.")
# Hint: Use np.setdiff1d()

# MEDIUM
print("\n--- MEDIUM ---")
print("\nQuestion 5.4: Test membership of elements from one array in another array.")
# Hint: Use np.isin() or np.in1d()

print("\nQuestion 5.5: Find the union of multiple arrays.")
# Hint: You can combine np.unique() with concatenation

# HARD
print("\n--- HARD ---")
print("\nQuestion 5.6: Create a function that finds common elements across a list of arrays.")
# Hint: Use multiple set operations or reduce with intersection


# =============================================================================
# TOPIC 6: SORTING AND SEARCHING ADVANCED
# =============================================================================

print("\n\n" + "="*60)
print("TOPIC 6: SORTING AND SEARCHING ADVANCED")
print("="*60)

# EASY
print("\n--- EASY ---")
print("Question 6.1: Sort an array and return the indices that would sort the array.")
# Hint: Use np.argsort()

print("\nQuestion 6.2: Find the index of the maximum value in an unsorted array.")
# Hint: Use np.argmax()

print("\nQuestion 6.3: Use np.searchsorted() on a sorted array to find where an element should be inserted.")
# Hint: The array must be sorted for searchsorted to work properly

# MEDIUM
print("\n--- MEDIUM ---")
print("\nQuestion 6.4: Sort a 2D array by the values in the first column.")
# Hint: Use np.argsort() on the first column, then index the rows

print("\nQuestion 6.5: Find the k smallest elements in an array without fully sorting.")
# Hint: Use np.argpartition() or np.sort() with slicing

# HARD
print("\n--- HARD ---")
print("\nQuestion 6.6: Implement an efficient function to find the median of each row in a 2D array.")
# Hint: Consider using np.sort() for this, or np.median() for comparison


# =============================================================================
# TOPIC 7: LINEAR ALGEBRA ADVANCED
# =============================================================================

print("\n\n" + "="*60)
print("TOPIC 7: LINEAR ALGEBRA ADVANCED")
print("="*60)

# EASY
print("\n--- EASY ---")
print("Question 7.1: Find the eigenvalues and eigenvectors of a 2x2 matrix.")
# Hint: Use np.linalg.eig()

print("\nQuestion 7.2: Perform Singular Value Decomposition (SVD) on a 3x3 matrix.")
# Hint: Use np.linalg.svd()

print("\nQuestion 7.3: Compute the determinant of a 4x4 matrix.")
# Hint: Use np.linalg.det()

# MEDIUM
print("\n--- MEDIUM ---")
print("\nQuestion 7.4: Solve a system of linear equations Ax = b.")
# Hint: Use np.linalg.solve()

print("\nQuestion 7.5: Compute the matrix rank of a 4x3 matrix.")
# Hint: Use np.linalg.matrix_rank()

# HARD
print("\n--- HARD ---")
print("\nQuestion 7.6: Create a function that performs QR decomposition and uses it to solve a system of equations.")
# Hint: Use np.linalg.qr() and then solve with the resulting matrices


# =============================================================================
# TOPIC 8: POLYNOMIAL OPERATIONS
# =============================================================================

print("\n\n" + "="*60)
print("TOPIC 8: POLYNOMIAL OPERATIONS")
print("="*60)

# EASY
print("\n--- EASY ---")
print("Question 8.1: Create a polynomial from coefficients [1, 0, -4] (x^2 - 4) and evaluate it at x=3.")
# Hint: Use np.poly1d() to create polynomial, then call the object with a value

print("\nQuestion 8.2: Find the roots of polynomial x^2 - 5x + 6.")
# Hint: Use np.roots() or get roots from a poly1d object

print("\nQuestion 8.3: Add two polynomials defined by their coefficients.")
# Hint: You can use numpy arrays for basic operations or poly1d objects

# MEDIUM
print("\n--- MEDIUM ---")
print("\nQuestion 8.4: Fit a polynomial of degree 3 to a set of x, y data points.")
# Hint: Use np.polyfit()

print("\nQuestion 8.5: Find the derivative of a polynomial using NumPy functions.")
# Hint: Use np.polyder()

# HARD
print("\n--- HARD ---")
print("\nQuestion 8.6: Create a function that interpolates data using polynomial fitting and evaluates at new points.")
# Hint: Combine polyfit and polyval functions


# =============================================================================
# TOPIC 9: INTERPOLATION FUNCTIONS
# =============================================================================

print("\n\n" + "="*60)
print("TOPIC 9: INTERPOLATION FUNCTIONS")
print("="*60)

# EASY
print("\n--- EASY ---")
print("Question 9.1: Perform 1D linear interpolation between known data points.")
# Hint: Use np.interp()

print("\nQuestion 9.2: Create evenly spaced sample points using np.linspace for interpolation.")
# Hint: This is often used as input for interpolation functions

print("\nQuestion 9.3: Interpolate at a single point between two known values.")
# Hint: Simple usage of np.interp with scalar inputs

# MEDIUM
print("\n--- MEDIUM ---")
print("\nQuestion 9.4: Perform interpolation on a non-linear function like sine.")
# Hint: Create x, y points of a sine wave, then interpolate between them

print("\nQuestion 9.5: Use interpolation to upsample an array by a factor of 2.")
# Hint: Create a new x-axis with more points and interpolate the original values

# HARD
print("\n--- HARD ---")
print("\nQuestion 9.6: Implement a function that approximates a function using piecewise linear interpolation and evaluates its accuracy.")
# Hint: Compare interpolated values with actual function values


# =============================================================================
# TOPIC 10: MEMORY MANAGEMENT
# =============================================================================

print("\n\n" + "="*60)
print("TOPIC 10: MEMORY MANAGEMENT")
print("="*60)

# EASY
print("\n--- EASY ---")
print("Question 10.1: Check if an array is contiguous in memory (C order).")
# Hint: Use .flags attribute or np.iscontiguous()

print("\nQuestion 10.2: Create a view of an array and verify it shares memory with the original.")
# Hint: Use .view() or slice an array

print("\nQuestion 10.3: Compare the memory usage (in bytes) of two arrays.")
# Hint: Use .nbytes attribute

# MEDIUM
print("\n--- MEDIUM ---")
print("\nQuestion 10.4: Create a copy of an array with a specific memory layout (C or Fortran order).")
# Hint: Use np.array() with order parameter or np.ascontiguousarray()

print("\nQuestion 10.5: Explain the difference between C and Fortran memory ordering.")
# Hint: Consider how elements are stored in memory linearly

# HARD
print("\n--- HARD ---")
print("\nQuestion 10.6: Demonstrate the performance difference between C-ordered and Fortran-ordered arrays when doing row vs column operations.")
# Hint: Create large arrays with different ordering and time operations