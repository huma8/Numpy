"""
NumPy Comprehensive Exam - Solutions
====================================

This file contains solutions to the NumPy exam questions.
Each solution corresponds to the questions in exam.py
"""

import numpy as np


# =============================================================================
# TOPIC 1: BASIC ARRAY INITIALIZATION AND PROPERTIES - SOLUTIONS
# =============================================================================

print("="*60)
print("TOPIC 1: BASIC ARRAY INITIALIZATION AND PROPERTIES - SOLUTIONS")
print("="*60)

# EASY
print("\n--- EASY ---")
print("Solution 1.1:")
arr = np.array([5, 10, 15, 20])
print(f"Array: {arr}")
print(f"Shape: {arr.shape}, Size: {arr.size}")

print("\nSolution 1.2:")
scalar_arr = np.array(42)
print(f"Scalar array: {scalar_arr}")
print(f"Dimensions: {scalar_arr.ndim}")

print("\nSolution 1.3:")
print(f"NumPy version: {np.__version__}")

# MEDIUM
print("\n--- MEDIUM ---")
print("Solution 1.4:")
arr_2d = np.array([[1, 2, 3], [4, 5, 6]])
print(f"Array: {arr_2d}")
print(f"Dimensions: {arr_2d.ndim}")
print(f"Shape: {arr_2d.shape}")
print(f"Size: {arr_2d.size}")

print("\nSolution 1.5:")
arr = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
result = arr * 3
print(f"Result: {result}")

# HARD
print("\n--- HARD ---")
print("Solution 1.6:")
identity = np.array([[1, 0, 0], [0, 1, 0], [0, 0, 1]])
test_vector = np.array([[5], [10], [15]])
result = np.dot(identity, test_vector)
print(f"Identity matrix:\n{identity}")
print(f"Test vector:\n{test_vector}")
print(f"Product:\n{result}")
print(f"Are they equal? {np.array_equal(test_vector, result)}")


# =============================================================================
# TOPIC 2: MULTI-DIMENSIONAL ARRAYS - SOLUTIONS
# =============================================================================

print("\n\n" + "="*60)
print("TOPIC 2: MULTI-DIMENSIONAL ARRAYS - SOLUTIONS")
print("="*60)

# EASY
print("\n--- EASY ---")
print("Solution 2.1:")
arr_3d = np.random.randint(0, 10, size=(2, 3, 2))
print(f"3D array:\n{arr_3d}")

print("\nSolution 2.2:")
arr = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])
print(f"arr[0, 1, 0] = {arr[0, 1, 0]}")  # Should be 3

print("\nSolution 2.3:")
zeros_arr = np.zeros((3, 4, 2))
print(f"Shape: {zeros_arr.shape}")

# MEDIUM
print("\n--- MEDIUM ---")
print("Solution 2.4:")
arr = np.arange(24).reshape((3, 2, 4))
print(f"Array value at [1, 2, 3]: {arr[1, 2, 3]}")

print("\nSolution 2.5:")
arr = np.random.rand(4, 3, 2)
slice_result = arr[0, :, :]
print(f"Shape of slice: {slice_result.shape}")

# HARD
print("\n--- HARD ---")
print("Solution 2.6:")
arr_4d = np.zeros((2, 3, 2, 2))
for i in range(2):
    for j in range(3):
        for k in range(2):
            for l in range(2):
                arr_4d[i, j, k, l] = [[i, j], [k, l]][k][l]
print(f"4D array shape: {arr_4d.shape}")


# =============================================================================
# TOPIC 3: ARRAY RESHAPING - SOLUTIONS
# =============================================================================

print("\n\n" + "="*60)
print("TOPIC 3: ARRAY RESHAPING - SOLUTIONS")
print("="*60)

# EASY
print("\n--- EASY ---")
print("Solution 3.1:")
arr = np.array([1, 2, 3, 4, 5, 6])
reshaped = arr.reshape((2, 3))
print(f"Reshaped array:\n{reshaped}")

print("\nSolution 3.2:")
arr = np.arange(12)
reshaped_3d = arr.reshape((2, 2, 3))
print(f"3D array shape: {reshaped_3d.shape}")

print("\nSolution 3.3:")
print("You cannot reshape an array of size 10 to shape (3, 3) because 3*3=9, not 10. This will raise a ValueError.")

# MEDIUM
print("\n--- MEDIUM ---")
print("Solution 3.4:")
arr = np.arange(24)
reshaped = arr.reshape((4, -1))
print(f"Shape: {reshaped.shape}, The inferred dimension is {reshaped.shape[1]}")

print("\nSolution 3.5:")
arr = np.arange(9).reshape((3, 3))
flattened1 = arr.flatten()
flattened2 = arr.ravel()
print(f"Flattened with flatten(): {flattened1}")
print(f"Flattened with ravel(): {flattened2}")

# HARD
print("\n--- HARD ---")
print("Solution 3.6:")
arr = np.arange(24).reshape((6, 4))
arr_3d = arr.reshape((3, 2, 4))
arr_4d = arr_3d.reshape((3, 1, 2, 4))
print(f"Original shape: (6, 4)")
print(f"After 3D reshape: {arr_3d.shape}")
print(f"After 4D reshape: {arr_4d.shape}")


# =============================================================================
# TOPIC 4: ARRAY SLICING - SOLUTIONS
# =============================================================================

print("\n\n" + "="*60)
print("TOPIC 4: ARRAY SLICING - SOLUTIONS")
print("="*60)

# EASY
print("\n--- EASY ---")
print("Solution 4.1:")
arr = np.array([10, 20, 30, 40, 50])
sliced = arr[1:4]
print(f"Sliced array: {sliced}")

print("\nSolution 4.2:")
arr = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
element = arr[1, 2]
print(f"Element at [1, 2]: {element}")

print("\nSolution 4.3:")
arr = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
last_row = arr[-1]
print(f"Last row: {last_row}")

# MEDIUM
print("\n--- MEDIUM ---")
print("Solution 4.4:")
arr = np.arange(9).reshape((3, 3))
diagonal = arr.diagonal()
print(f"Diagonal elements: {diagonal}")

print("\nSolution 4.5:")
arr = np.arange(16).reshape((4, 4))
sliced = arr[-2:, :2]
print(f"Sliced array:\n{sliced}")

print("\nSolution 4.6:")
arr = np.array([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]])
sliced = arr[::2, ::2]
print(f"Sliced array:\n{sliced}")

# HARD
print("\n--- HARD ---")
print("Solution 4.7:")
arr = np.arange(24).reshape((4, 3, 2))
result = arr[::2]  # First dimension indices 0, 2 (even)
print(f"Even first dimension selection shape: {result.shape}")


# =============================================================================
# TOPIC 5: ARITHMETIC OPERATIONS - SOLUTIONS
# =============================================================================

print("\n\n" + "="*60)
print("TOPIC 5: ARITHMETIC OPERATIONS - SOLUTIONS")
print("="*60)

# EASY
print("\n--- EASY ---")
print("Solution 5.1:")
arr = np.array([1, 2, 3, 4])
result = arr * 5
print(f"Result: {result}")

print("\nSolution 5.2:")
arr1 = np.array([1, 2, 3])
arr2 = np.array([4, 5, 6])
result = arr1 + arr2
print(f"Sum: {result}")

print("\nSolution 5.3:")
arr = np.array([10, 20, 30, 40])
result = arr - 5
print(f"Result: {result}")

# MEDIUM
print("\n--- MEDIUM ---")
print("Solution 5.4:")
arr = np.arange(9).reshape((3, 3))
sqrt_arr = np.sqrt(arr)
print(f"Original array:\n{arr}")
print(f"Square root array:\n{sqrt_arr}")

print("\nSolution 5.5:")
arr1 = np.random.randint(1, 10, (3, 3))
arr2 = np.random.randint(1, 10, (3, 3))
result = arr1 * arr2
print(f"Element-wise multiplication:\n{result}")

print("\nSolution 5.6:")
arr = np.array([-1, 2, -3, 4])
abs_arr = np.abs(arr)
print(f"Original: {arr}")
print(f"Absolute values: {abs_arr}")

# HARD
print("\n--- HARD ---")
print("Solution 5.7:")
def arithmetic_operations(arr1, arr2):
    return {
        'addition': arr1 + arr2,
        'subtraction': arr1 - arr2,
        'multiplication': arr1 * arr2,
        'division': arr1 / arr2,
        'power': arr1 ** arr2
    }

# Example usage
a = np.array([2, 3, 4])
b = np.array([1, 2, 2])
results = arithmetic_operations(a, b)
for op, result in results.items():
    print(f"{op}: {result}")


# =============================================================================
# TOPIC 6: BROADCASTING - SOLUTIONS
# =============================================================================

print("\n\n" + "="*60)
print("TOPIC 6: BROADCASTING - SOLUTIONS")
print("="*60)

# EASY
print("\n--- EASY ---")
print("Solution 6.1:")
arr = np.array([1, 2, 3, 4])
result = arr + 10
print(f"Result: {result}")

print("\nSolution 6.2:")
arr = np.random.randint(1, 10, (3, 3))
result = arr + 5
print(f"3x3 array with 5 added:\n{result}")

print("\nSolution 6.3:")
arr_2d = np.random.randint(1, 10, (3, 4))
arr_1d = np.array([1, 2, 3, 4])
result = arr_2d + arr_1d
print(f"Result shape: {result.shape}")

# MEDIUM
print("\n--- MEDIUM ---")
print("Solution 6.4:")
arr_2d = np.random.randint(1, 10, (4, 3))
arr_1d = np.array([1, 2, 3])
result = arr_2d + arr_1d
print(f"Result shape: {result.shape}")
print(f"The 1D array is broadcasted along the last axis (columns)")

print("\nSolution 6.5:")
arr1 = np.random.randint(1, 10, (4, 1, 3))
arr2 = np.random.randint(1, 10, (1, 2, 3))
result = arr1 + arr2
print(f"Result shape: {result.shape}")  # Should be (4, 2, 3)

# HARD
print("\n--- HARD ---")
print("Solution 6.6:")
print("The operation fails because for broadcasting to work, corresponding dimensions must either be equal or one of them must be 1. In (4, 4) + (4, 2), the last dimensions are 4 and 2, which are neither equal nor is one of them 1.")


# =============================================================================
# TOPIC 7: USEFUL FUNCTIONS - SOLUTIONS
# =============================================================================

print("\n\n" + "="*60)
print("TOPIC 7: USEFUL FUNCTIONS - SOLUTIONS")
print("="*60)

# EASY
print("\n--- EASY ---")
print("Solution 7.1:")
zeros_arr = np.zeros((3, 3))
print(f"Zeros array:\n{zeros_arr}")

print("\nSolution 7.2:")
ones_arr = np.ones((2, 4))
print(f"Ones array:\n{ones_arr}")

print("\nSolution 7.3:")
filled_arr = np.full((2, 2, 2), 7)
print(f"Filled array:\n{filled_arr}")

# MEDIUM
print("\n--- MEDIUM ---")
print("Solution 7.4:")
linspace_arr = np.linspace(0, 10, 5)
print(f"Linspace array: {linspace_arr}")

print("\nSolution 7.5:")
arange_arr = np.arange(0, 15, 3)
print(f"Arange array: {arange_arr}")

print("\nSolution 7.6:")
identity_matrix = np.eye(4)
print(f"Identity matrix:\n{identity_matrix}")

# HARD
print("\n--- HARD ---")
print("Solution 7.7:")
def generate_matrix_with_stats(shape, low=0, high=10):
    matrix = np.random.randint(low, high, shape)
    stats = {
        'mean': np.mean(matrix),
        'std': np.std(matrix),
        'min': np.min(matrix),
        'max': np.max(matrix)
    }
    return matrix, stats

matrix, stats = generate_matrix_with_stats((3, 3))
print(f"Matrix:\n{matrix}")
print(f"Stats: {stats}")


# =============================================================================
# TOPIC 8: AGGREGATION FUNCTIONS - SOLUTIONS
# =============================================================================

print("\n\n" + "="*60)
print("TOPIC 8: AGGREGATION FUNCTIONS - SOLUTIONS")
print("="*60)

# EASY
print("\n--- EASY ---")
print("Solution 8.1:")
arr = np.array([1, 2, 3, 4, 5])
total = arr.sum()
print(f"Sum: {total}")

print("\nSolution 8.2:")
arr = np.array([10, 5, 8, 20, 3])
print(f"Min: {arr.min()}, Max: {arr.max()}")

print("\nSolution 8.3:")
arr = np.array([2, 4, 6, 8])
mean = arr.mean()
print(f"Mean: {mean}")

# MEDIUM
print("\n--- MEDIUM ---")
print("Solution 8.4:")
arr = np.arange(9).reshape((3, 3))
row_sums = arr.sum(axis=1)
print(f"Row sums: {row_sums}")

print("\nSolution 8.5:")
arr = np.random.randint(1, 100, (3, 3))
max_idx = arr.argmax()
print(f"Index of max value in flattened array: {max_idx}")

print("\nSolution 8.6:")
arr = np.random.rand(3, 4)
std_axis0 = arr.std(axis=0)
print(f"Standard deviation along axis 0: {std_axis0}")

# HARD
print("\n--- HARD ---")
print("Solution 8.7:")
arr_3d = np.random.rand(2, 3, 4)
mean_axis0 = arr_3d.mean(axis=0)  # Shape (3, 4)
mean_axis1 = arr_3d.mean(axis=1)  # Shape (2, 4)
mean_axis2 = arr_3d.mean(axis=2)  # Shape (2, 3)

print(f"Original shape: {arr_3d.shape}")
print(f"Mean along axis 0 shape: {mean_axis0.shape}")
print(f"Mean along axis 1 shape: {mean_axis1.shape}")
print(f"Mean along axis 2 shape: {mean_axis2.shape}")


# =============================================================================
# TOPIC 9: FILTERING AND BOOLEAN OPERATIONS - SOLUTIONS
# =============================================================================

print("\n\n" + "="*60)
print("TOPIC 9: FILTERING AND BOOLEAN OPERATIONS - SOLUTIONS")
print("="*60)

# EASY
print("\n--- EASY ---")
print("Solution 9.1:")
arr = np.array([1, 2, 3, 4, 5, 6])
filtered = arr[arr > 3]
print(f"Elements > 3: {filtered}")

print("\nSolution 9.2:")
arr = np.array([10, 15, 8, 23, 4, 16, 40])
even_elements = arr[arr % 2 == 0]
print(f"Even elements: {even_elements}")

print("\nSolution 9.3:")
arr = np.array([1, 2, 3, 4, 5])
condition = arr < 4
print(f"Condition (arr < 4): {condition}")

# MEDIUM
print("\n--- MEDIUM ---")
print("Solution 9.4:")
arr = np.random.randint(1, 20, (3, 4))
filtered = arr[(arr >= 5) & (arr <= 15)]
print(f"Elements between 5 and 15: {filtered}")

print("\nSolution 9.5:")
arr = np.array([-1, 2, -3, 4, -5, 6])
arr_positive = np.where(arr < 0, 0, arr)
print(f"Negatives replaced with 0: {arr_positive}")

print("\nSolution 9.6:")
arr = np.array([1, 12, 5, 18, 3, 22])
arr[arr > 10] = 99
print(f"After replacing > 10 with 99: {arr}")

# HARD
print("\n--- HARD ---")
print("Solution 9.7:")
def filter_with_conditions(arr, conditions):
    """
    Filter array based on multiple conditions
    Conditions: list of lambda functions that take an array and return boolean array
    """
    combined_condition = np.ones_like(arr, dtype=bool)
    for condition in conditions:
        combined_condition &= condition(arr)
    return arr[combined_condition]

# Example usage
arr = np.array([1, 5, 8, 12, 15, 20, 25, 30])
conditions = [
    lambda x: x > 5,  # Greater than 5
    lambda x: x < 25,  # Less than 25
    lambda x: x % 2 == 0  # Even
]
result = filter_with_conditions(arr, conditions)
print(f"Elements that are >5, <25, and even: {result}")


# =============================================================================
# TOPIC 10: RANDOM NUMBERS - SOLUTIONS
# =============================================================================

print("\n\n" + "="*60)
print("TOPIC 10: RANDOM NUMBERS - SOLUTIONS")
print("="*60)

# EASY
print("\n--- EASY ---")
print("Solution 10.1:")
random_floats = np.random.random(5)
print(f"5 random floats: {random_floats}")

print("\nSolution 10.2:")
random_ints = np.random.randint(1, 101, 10)
print(f"10 random integers: {random_ints}")

print("\nSolution 10.3:")
np.random.seed(42)
arr1 = np.random.random(3)
print(f"First 3 random numbers: {arr1}")

np.random.seed(42)
arr2 = np.random.random(3)
print(f"Second 3 random numbers: {arr2}")
print(f"Are they equal? {np.array_equal(arr1, arr2)}")

# MEDIUM
print("\n--- MEDIUM ---")
print("Solution 10.4:")
random_arr = np.random.uniform(5, 15, (3, 3))
print(f"3x3 array between 5 and 15:\n{random_arr}")

print("\nSolution 10.5:")
arr = np.arange(10)
print(f"Original array: {arr}")
np.random.shuffle(arr)
print(f"Shuffled array: {arr}")

print("\nSolution 10.6:")
original_arr = np.array([10, 20, 30, 40, 50, 60, 70, 80, 90, 100])
selected = np.random.choice(original_arr, 3, replace=True)
print(f"3 randomly selected values: {selected}")

# HARD
print("\n--- HARD ---")
print("Solution 10.7:")
def generate_random_distributions(size=1000, normal_params=(0, 1), uniform_params=(0, 1), binomial_params=(10, 0.5)):
    """
    Generate different types of random distributions
    """
    distributions = {
        'normal': np.random.normal(*normal_params, size),
        'uniform': np.random.uniform(*uniform_params, size),
        'binomial': np.random.binomial(*binomial_params, size)
    }
    return distributions

dists = generate_random_distributions()
for name, values in dists.items():
    print(f"{name.capitalize()} distribution sample: {values[:5]}")  # First 5 values


# =============================================================================
# TOPIC 11: SAVING AND LOADING ARRAYS - SOLUTIONS
# =============================================================================

print("\n\n" + "="*60)
print("TOPIC 11: SAVING AND LOADING ARRAYS - SOLUTIONS")
print("="*60)

# EASY
print("\n--- EASY ---")
print("Solution 11.1:")
arr = np.array([1, 2, 3, 4, 5])
np.save("temp_test_array", arr)
print("Array saved to temp_test_array.npy")

print("\nSolution 11.2:")
loaded_arr = np.load("temp_test_array.npy")
print(f"Loaded array: {loaded_arr}")

print("\nSolution 11.3:")
print("The file format is .npy")

# MEDIUM
print("\n--- MEDIUM ---")
print("Solution 11.4:")
arr1 = np.array([1, 2, 3])
arr2 = np.array([[1, 2], [3, 4]])
arr3 = np.array([10, 20, 30, 40])

np.savez("temp_multiple_arrays.npz", array1=arr1, array2=arr2, array3=arr3)
loaded = np.load("temp_multiple_arrays.npz")

print(f"Loaded array1: {loaded['array1']}")
print(f"Loaded array2: {loaded['array2']}")
print(f"Loaded array3: {loaded['array3']}")

print("\nSolution 11.5:")
print("np.savez() saves multiple arrays in uncompressed .npz format, while np.savez_compressed() compresses the data to use less disk space, though it takes more time to save/load.")

# HARD
print("\n--- HARD ---")
print("Solution 11.6:")
import json
import time

def save_array_with_metadata(arr, filename, description=""):
    """Save array with metadata"""
    metadata = {
        "description": description,
        "creation_time": time.ctime(),
        "shape": arr.shape,
        "dtype": str(arr.dtype)
    }

    # Save array and metadata separately
    np.savez(filename, array=arr, metadata="")

    # For a complete solution, we'd need a more complex approach or use a different format
    # This is a simplified version
    meta_file = filename.replace('.npz', '_meta.json')
    with open(meta_file, 'w') as f:
        json.dump(metadata, f)

    print(f"Array and metadata saved to {filename} and {meta_file}")

def load_array_with_metadata(filename):
    """Load array with metadata"""
    arr_data = np.load(filename)
    arr = arr_data['array']

    meta_file = filename.replace('.npz', '_meta.json')
    with open(meta_file, 'r') as f:
        metadata = json.load(f)

    return arr, metadata

# Example usage
arr = np.random.rand(3, 4)
save_array_with_metadata(arr, "temp_array_with_meta.npz", "Test array with metadata")
loaded_arr, metadata = load_array_with_metadata("temp_array_with_meta.npz")
print(f"Array: shape={loaded_arr.shape}, dtype={loaded_arr.dtype}")
print(f"Metadata: {metadata}")


# =============================================================================
# TOPIC 12: DATA TYPES - SOLUTIONS
# =============================================================================

print("\n\n" + "="*60)
print("TOPIC 12: DATA TYPES - SOLUTIONS")
print("="*60)

# EASY
print("\n--- EASY ---")
print("Solution 12.1:")
arr = np.array([1, 2, 3], dtype=np.int16)
print(f"Array: {arr}, dtype: {arr.dtype}")

print("\nSolution 12.2:")
arr = np.array([1.5, 2.7, 3.14])
int_arr = arr.astype(np.int32)
print(f"Converted array: {int_arr}, dtype: {int_arr.dtype}")

print("\nSolution 12.3:")
print("The default dtype for float arrays is float64")

# MEDIUM
print("\n--- MEDIUM ---")
print("Solution 12.4:")
arr = np.array([1.5, 2.7, 3.14], dtype=np.float64)
print(f"Array: {arr}")
print(f"Memory usage: {arr.nbytes} bytes")

print("\nSolution 12.5:")
float_arr = np.array([-1.5, 0.0, 2.7, -0.1])
bool_arr = float_arr.astype(bool)
print(f"Float array: {float_arr}")
print(f"Boolean array: {bool_arr}")
print("Non-zero values become True, zero values become False")

print("\nSolution 12.6:")
arr = np.array(["hello", "world", "numpy"], dtype=np.str_)
print(f"String array: {arr}, dtype: {arr.dtype}")

# HARD
print("\n--- HARD ---")
print("Solution 12.7:")
obj_arr = np.array([42, 3.14, "hello", [1, 2, 3]], dtype=object)
print(f"Object array: {obj_arr}, dtype: {obj_arr.dtype}")

print("\nPerformance implications:")
print("- Object arrays store pointers to Python objects instead of native NumPy data types")
print("- This is slower than native NumPy operations")
print("- They use more memory than homogeneous arrays")
print("- They don't benefit from NumPy's vectorized operations")
print("- Operations on object arrays fall back to Python loops")

# Clean up temporary files
import os
for file in ["temp_test_array.npy", "temp_multiple_arrays.npz", "temp_array_with_meta.npz", "temp_array_with_meta_meta.json"]:
    if os.path.exists(file):
        os.remove(file)
