"""
NumPy Advanced Topics Review
============================

This file covers the advanced NumPy topics identified from your exam and notes as areas needing more practice:

1. Advanced Multi-dimensional Array Manipulation (examQ2-6)
2. Advanced Boolean Filtering with Multiple Conditions (examQ9-7) 
3. Advanced File I/O with Metadata (examQ11-6)

Each section includes explanations, examples, and exercises to practice.
"""

import numpy as np
import json
import time


# =============================================================================
# TOPIC 1: ADVANCED MULTI-DIMENSIONAL ARRAY MANIPULATION
# =============================================================================

print("="*70)
print("TOPIC 1: ADVANCED MULTI-DIMENSIONAL ARRAY MANIPULATION")
print("="*70)

print("""
This topic involves creating complex multi-dimensional arrays where each element
is assigned based on its position indices. It requires understanding of:

- Multi-dimensional indexing: arr[i, j, k, l] refers to element at position (i,j,k,l)
- Nested loops to iterate through dimensions
- Assigning values based on the indices of each position
""")

print("\n--- EXAMPLE: Creating a 4D array where each 2x2 matrix contains position info ---")
# Original challenge: Create 4D array (2, 3, 2, 2) where each 2x2 matrix at [i, j] 
# contains elements related to position indices [[i, j], [k, l]]

arr_4d = np.zeros((2, 3, 2, 2))
for i in range(2):
    for j in range(3):
        for k in range(2):  # First row, second row of 2x2 matrix
            for l in range(2):  # First col, second col of 2x2 matrix
                # Each 2x2 matrix at position [i, j] should incorporate indices
                # For simplicity, let's make element [i, j, k, l] = i + j + k + l
                arr_4d[i, j, k, l] = i*100 + j*10 + k*5 + l

print("4D array shape:", arr_4d.shape)
print("Sample slice [0, 0, :, :] (first 2x2 matrix):")
print(arr_4d[0, 0, :, :])
print("\nSample slice [1, 2, :, :] (last 2x2 matrix):")
print(arr_4d[1, 2, :, :])

print("\n--- EXERCISES FOR TOPIC 1 ---")
print("1. Create a 3D array of shape (3, 2, 4) where each element at position [i, j, k] contains the value i*j + k")
ex1_arr = np.zeros((3, 2, 4))
for i in range(3):
    for j in range(2):
        for k in range(4):
            ex1_arr[i, j, k] = i * j + k

print("Exercise 1 result shape:", ex1_arr.shape)
print("Sample values:")
print("ex1_arr[1, 1, :] =", ex1_arr[1, 1, :])
print("ex1_arr[2, 0, :] =", ex1_arr[2, 0, :])

print("\n2. Create a 4D array of shape (2, 2, 3, 3) where each 3x3 matrix at [i, j] contains values from (i+j) to (i+j+8) arranged in a 3x3 grid.")
ex2_arr = np.zeros((2, 2, 3, 3))
for i in range(2):
    for j in range(2):
        base_value = i + j
        # Fill the 3x3 matrix with values from base_value to base_value+8
        for k in range(3):
            for l in range(3):
                ex2_arr[i, j, k, l] = base_value + (k * 3 + l)

print("Exercise 2 result shape:", ex2_arr.shape)
print("Sample 3x3 matrix at [0, 1]:")
print(ex2_arr[0, 1, :, :])
print("Sample 3x3 matrix at [1, 1]:")
print(ex2_arr[1, 1, :, :])


# =============================================================================
# TOPIC 2: ADVANCED BOOLEAN FILTERING WITH MULTIPLE CONDITIONS
# =============================================================================

print("\n\n" + "="*70)
print("TOPIC 2: ADVANCED BOOLEAN FILTERING WITH MULTIPLE CONDITIONS")
print("="*70)

print("""
This topic involves creating flexible filtering functions that can apply 
multiple conditions to an array. Key concepts include:

- Boolean indexing: Using arrays of True/False values to select elements
- Logical operators: Using & (and), | (or), and ~ (not) to combine conditions  
- Lambda functions: Creating flexible, reusable condition functions
- Combining multiple boolean masks: Operations like condition1 & condition2
""")

print("\n--- EXAMPLE: Function that filters with multiple conditions ---")

def filter_with_conditions(arr, conditions, logic='AND'):
    """
    Filter array based on multiple conditions
    Conditions: list of lambda functions that take an array and return boolean array
    logic: 'AND' to satisfy all conditions, 'OR' to satisfy any condition
    """
    if not conditions:
        return arr
        
    if logic == 'AND':
        # Start with all True, then apply conditions with AND
        combined_condition = np.ones_like(arr, dtype=bool)
        for condition in conditions:
            combined_condition &= condition(arr)
    else:  # OR logic
        # Start with all False, then apply conditions with OR
        combined_condition = np.zeros_like(arr, dtype=bool)
        for condition in conditions:
            combined_condition |= condition(arr)
    
    return arr[combined_condition]

# Example usage
arr = np.array([1, 5, 8, 12, 15, 20, 25, 30, 35, 40])
print("Original array:", arr)

conditions = [
    lambda x: x > 5,      # Greater than 5
    lambda x: x < 35,     # Less than 35
    lambda x: x % 2 == 0  # Even numbers
]

result_and = filter_with_conditions(arr, conditions, logic='AND')
result_or = filter_with_conditions(arr, conditions, logic='OR')

print("Elements that are >5 AND <35 AND even:", result_and)
print("Elements that are >5 OR <35 OR even:", result_or)

print("\n--- EXERCISES FOR TOPIC 2 ---")
print("1. Create a function that filters an array based on a list of conditions, but allows either ALL conditions to be true (AND) or ANY condition to be true (OR).")
# Already implemented above as filter_with_conditions

print("\n2. Given an array of student grades, filter students who have grades between 80 and 90 AND have an even grade number.")
grades = np.array([75, 82, 88, 91, 76, 84, 95, 86, 79, 92, 80])
print("Grades:", grades)

# Condition 1: Between 80 and 90 (inclusive)
condition1 = (grades >= 80) & (grades <= 90)
# Condition 2: Even number
condition2 = grades % 2 == 0
# Both conditions
filtered_grades = grades[condition1 & condition2]

print("Grades between 80-90 AND even:", filtered_grades)


# =============================================================================
# TOPIC 3: ADVANCED FILE I/O WITH METADATA
# =============================================================================

print("\n\n" + "="*70)
print("TOPIC 3: ADVANCED FILE I/O WITH METADATA")
print("="*70)

print("""
This topic combines file handling with metadata management. Key aspects include:

- Saving arrays with np.savez() or np.savez_compressed() for multiple arrays
- Managing metadata separately (e.g., using JSON format)
- Understanding different file formats (.npy, .npz) and when to use each
- Proper file path management and cleanup
""")

print("\n--- EXAMPLE: Saving arrays with metadata ---")

def save_array_with_metadata(arr, filename, description=""):
    """Save array with metadata"""
    metadata = {
        "description": description,
        "creation_time": time.ctime(),
        "shape": arr.shape,
        "dtype": str(arr.dtype),
        "size": arr.size,
        "mean": float(np.mean(arr)) if arr.dtype.kind in 'biufc' else "N/A",
        "std": float(np.std(arr)) if arr.dtype.kind in 'biufc' else "N/A"
    }

    # Save the array
    np.savez(filename, array=arr)
    
    # Save metadata separately
    meta_file = filename.replace('.npz', '_meta.json')
    with open(meta_file, 'w') as f:
        json.dump(metadata, f, indent=2)

def load_array_with_metadata(filename):
    """Load array with metadata"""
    # Load the array
    arr_data = np.load(filename)
    arr = arr_data['array']
    
    # Load the metadata
    meta_file = filename.replace('.npz', '_meta.json')
    with open(meta_file, 'r') as f:
        metadata = json.load(f)
        
    return arr, metadata

# Example usage
example_arr = np.random.rand(3, 4)
print("Original array shape:", example_arr.shape)
print("Sample values:\n", example_arr[:2, :2])

# Save with metadata
save_array_with_metadata(example_arr, "temp_example.npz", "Example array with metadata")

# Load with metadata
loaded_arr, metadata = load_array_with_metadata("temp_example.npz")
print("\nLoaded array shape:", loaded_arr.shape)
print("Metadata:", metadata)

# Clean up
import os
for file in ["temp_example.npz", "temp_example_meta.json"]:
    if os.path.exists(file):
        os.remove(file)

print("\n--- EXERCISES FOR TOPIC 3 ---")
print("1. Create a function that saves multiple arrays to a single file, along with metadata about each array (name, description, creation time).")

def save_multiple_arrays_with_metadata(arrays_dict, filename):
    """Save multiple arrays with individual metadata"""
    # Separate arrays and metadata
    arrays_data = {}
    metadata = {}
    
    for name, arr in arrays_dict.items():
        arrays_data[name] = arr
        metadata[name] = {
            "description": f"Array named {name}",
            "creation_time": time.ctime(),
            "shape": arr.shape,
            "dtype": str(arr.dtype),
            "size": arr.size
        }
    
    # Save arrays
    np.savez(filename, **arrays_data)
    
    # Save metadata separately
    meta_file = filename.replace('.npz', '_meta.json')
    with open(meta_file, 'w') as f:
        json.dump(metadata, f, indent=2)

# Example usage
arrays_to_save = {
    "matrix_a": np.random.rand(2, 3),
    "matrix_b": np.random.randint(0, 10, (4, 4)),
    "vector_c": np.array([1, 2, 3, 4, 5])
}

save_multiple_arrays_with_metadata(arrays_to_save, "temp_multiple.npz")

# Load and verify
loaded_data = np.load("temp_multiple.npz")
with open("temp_multiple_meta.json", 'r') as f:
    loaded_metadata = json.load(f)

print("Saved arrays:", list(loaded_data.keys()))
print("Metadata for matrix_a:", loaded_metadata["matrix_a"])

# Clean up
for file in ["temp_multiple.npz", "temp_multiple_meta.json"]:
    if os.path.exists(file):
        os.remove(file)

print("\n2. Write a function that combines array loading with validation - it checks if the loaded array matches expected shape/dtype.")

def load_with_validation(filename, expected_shape=None, expected_dtype=None):
    """Load array and validate against expected parameters"""
    arr_data = np.load(filename)
    
    # Assuming the file contains a single array with key 'array'
    if 'array' in arr_data:
        arr = arr_data['array']
    else:
        # If there's only one key, use that
        arr = arr_data[arr_data.files[0]]
    
    # Validate shape if provided
    if expected_shape is not None:
        if arr.shape != expected_shape:
            raise ValueError(f"Expected shape {expected_shape}, got {arr.shape}")
    
    # Validate dtype if provided
    if expected_dtype is not None:
        if arr.dtype != expected_dtype:
            raise ValueError(f"Expected dtype {expected_dtype}, got {arr.dtype}")
    
    return arr

# Example: Save and load with validation
test_arr = np.array([[1, 2, 3], [4, 5, 6]], dtype=np.int32)
np.save("temp_validation.npy", test_arr)

# Valid load
loaded_valid = load_with_validation("temp_validation.npy", expected_shape=(2, 3), expected_dtype=np.int32)
print("Loaded array successfully with validation:", loaded_valid.shape, loaded_valid.dtype)

# Clean up
os.remove("temp_validation.npy")

print("\n" + "="*70)
print("SUMMARY")
print("="*70)
print("This review covered three advanced NumPy topics:")
print("1. Advanced Multi-dimensional Array Manipulation")
print("2. Advanced Boolean Filtering with Multiple Conditions") 
print("3. Advanced File I/O with Metadata")
print("\nPractice these concepts to strengthen your NumPy skills!")