"""
NumPy Comprehensive Exam
========================

This exam tests your knowledge of NumPy fundamentals covered in the learning project.
Each topic has easy, medium, and hard questions in that order.
"""

import numpy as np


# =============================================================================
# TOPIC 1: BASIC ARRAY INITIALIZATION AND PROPERTIES
# =============================================================================

print("="*60)
print("TOPIC 1: BASIC ARRAY INITIALIZATION AND PROPERTIES")
print("="*60)

# EASY
print("\n--- EASY ---")
print("Question 1.1: Create a 1D NumPy array with values [5, 10, 15, 20] and print its shape and size.")
# Hint: Use np.array() to create the array

print("\nQuestion 1.2: Create a scalar array with the value 42 and print its dimension.")
# Hint: A scalar array has 0 dimensions

print("\nQuestion 1.3: Find the version of NumPy you are using.")
# Hint: Check np.__version__ attribute

# MEDIUM
print("\n--- MEDIUM ---")
print("\nQuestion 1.4: Create a 2D array with nested lists [[1, 2, 3], [4, 5, 6]] and print the number of dimensions, shape, and total size.")
# Hint: Use the .ndim, .shape, and .size attributes

print("\nQuestion 1.5: Create an array from the list [[1, 2, 3], [4, 5, 6], [7, 8, 9]] and multiply every element by 3, then print the result.")
# Hint: You can multiply arrays directly by scalars

# HARD
print("\n--- HARD ---")
print("\nQuestion 1.6: Create a 3x3 identity matrix using np.array() (not np.eye()) and verify that multiplying it by any 3x1 vector returns the same vector.")
# Hint: An identity matrix has 1s on the diagonal and 0s elsewhere


# =============================================================================
# TOPIC 2: MULTI-DIMENSIONAL ARRAYS
# =============================================================================

print("\n\n" + "="*60)
print("TOPIC 2: MULTI-DIMENSIONAL ARRAYS")
print("="*60)

# EASY
print("\n--- EASY ---")
print("Question 2.1: Create a 3D array with shape (2, 3, 2) filled with random integers between 0 and 9.")
# Hint: Use np.random.randint() with size parameter

print("\nQuestion 2.2: Given array arr = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]]), what is arr[0, 1, 0]? Print the result.")
# Hint: Count dimensions from the outside in

print("\nQuestion 2.3: Create a 4x3x2 array of zeros and print its shape.")
# Hint: Use np.zeros() with a tuple for the shape

# MEDIUM
print("\n--- MEDIUM ---")
print("\nQuestion 2.4: Create a 3D array of shape (2, 3, 4) with values from 0 to 23 in order, then print the value at [1, 2, 3].")
# Hint: Use np.arange() followed by reshape()

print("\nQuestion 2.5: Given a 3D array arr = np.random.rand(4, 3, 2), extract the slice corresponding to all rows of the first face (index 0) and print its shape.")
# Hint: Use slicing like arr[0, :, :]

# HARD
print("\n--- HARD ---")
print("\nQuestion 2.6: Create a 4D array of shape (2, 3, 2, 2) where each 2x2 matrix contains its position index as [[i, j], [k, l]].")
# Hint: This requires creative use of np.indices() or manual assignment


# =============================================================================
# TOPIC 3: ARRAY RESHAPING
# =============================================================================

print("\n\n" + "="*60)
print("TOPIC 3: ARRAY RESHAPING")
print("="*60)

# EASY
print("\n--- EASY ---")
print("Question 3.1: Create an array with values [1, 2, 3, 4, 5, 6] and reshape it to (2, 3).")
# Hint: Use .reshape() method

print("\nQuestion 3.2: Create a 1D array with 12 elements and reshape it to 3D with shape (2, 2, 3).")
# Hint: The total number of elements must remain the same

print("\nQuestion 3.3: What happens if you try to reshape an array of size 10 to shape (3, 3)? Explain.")
# Hint: Check if 3x3 = 10

# MEDIUM
print("\n--- MEDIUM ---")
print("\nQuestion 3.4: Create an array with 24 elements and reshape to (4, -1). What is the inferred dimension?")
# Hint: -1 tells NumPy to calculate the appropriate dimension

print("\nQuestion 3.5: Flatten a 3x3 array back to 1D using two different methods.")
# Hint: .flatten() and .ravel() methods

# HARD
print("\n--- HARD ---")
print("\nQuestion 3.6: Given a 2D array of shape (6, 4), reshape it to a 3D array of shape (3, 2, 4) and then to a 4D array of shape (3, 1, 2, 4).")
# Hint: Each reshape operation must preserve the total number of elements


# =============================================================================
# TOPIC 4: ARRAY SLICING
# =============================================================================

print("\n\n" + "="*60)
print("TOPIC 4: ARRAY SLICING")
print("="*60)

# EASY
print("\n--- EASY ---")
print("Question 4.1: Create array [10, 20, 30, 40, 50] and slice elements from index 1 to 4.")
# Hint: Use the syntax [start:end]

print("\nQuestion 4.2: Create a 2D array [[1, 2, 3], [4, 5, 6], [7, 8, 9]] and access the element at row 1, column 2.")
# Hint: Use [row, column] indexing

print("\nQuestion 4.3: Create a 2D array [[1, 2, 3], [4, 5, 6], [7, 8, 9]] and get the last row.")
# Hint: Use negative indexing or [-1]

# MEDIUM
print("\n--- MEDIUM ---")
print("\nQuestion 4.4: Create a 3x3 array and extract the diagonal elements as a 1D array.")
# Hint: Use diagonal indexing

print("\nQuestion 4.5: Create a 4x4 array and slice only the last 2 rows and first 2 columns.")
# Hint: Use [row_slice, col_slice] syntax

print("\nQuestion 4.6: Given array [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]], slice every other row and column starting from index 0.")
# Hint: Use step parameter in slicing [::step]

# HARD
print("\n--- HARD ---")
print("\nQuestion 4.7: Create a 3D array of shape (4, 3, 2) and get all elements where the first dimension is even.")
# Hint: Use fancy indexing or boolean indexing


# =============================================================================
# TOPIC 5: ARITHMETIC OPERATIONS
# =============================================================================

print("\n\n" + "="*60)
print("TOPIC 5: ARITHMETIC OPERATIONS")
print("="*60)

# EASY
print("\n--- EASY ---")
print("Question 5.1: Create an array [1, 2, 3, 4] and multiply each element by 5.")
# Hint: Use scalar multiplication

print("\nQuestion 5.2: Create two arrays [1, 2, 3] and [4, 5, 6], then add them element-wise.")
# Hint: Use + operator

print("\nQuestion 5.3: Create an array [10, 20, 30, 40] and subtract 5 from each element.")
# Hint: Use scalar subtraction

# MEDIUM
print("\n--- MEDIUM ---")
print("\nQuestion 5.4: Create a 2D array and apply the square root function to each element.")
# Hint: Use np.sqrt() function

print("\nQuestion 5.5: Create two 2D arrays of the same shape and multiply them element-wise.")
# Hint: Use * operator for element-wise multiplication

print("\nQuestion 5.6: Create an array and calculate the absolute value of each element.")
# Hint: Use np.abs() or np.absolute() function

# HARD
print("\n--- HARD ---")
print("\nQuestion 5.7: Create a function that takes two arrays and performs element-wise: addition, subtraction, multiplication, division, and power operations. Return all results in a dictionary.")
# Hint: Use standard arithmetic operators: +, -, *, /, **


# =============================================================================
# TOPIC 6: BROADCASTING
# =============================================================================

print("\n\n" + "="*60)
print("TOPIC 6: BROADCASTING")
print("="*60)

# EASY
print("\n--- EASY ---")
print("Question 6.1: What is broadcasting in NumPy? Add a scalar 10 to array [1, 2, 3, 4].")
# Hint: Broadcasting allows operations on arrays of different shapes

print("\nQuestion 6.2: Create a 3x3 array and add the scalar 5 to every element using broadcasting.")
# Hint: Scalars are broadcast to arrays of any shape

print("\nQuestion 6.3: Create a 2D array of shape (3, 4) and add a 1D array of 4 elements along axis 1.")
# Hint: The 1D array will be broadcasted along the columns

# MEDIUM
print("\n--- MEDIUM ---")
print("\nQuestion 6.4: Create a 4x3 array and add a 1D array of 3 elements. Explain what happens.")
# Hint: The 1D array is broadcasted along the last axis

print("\nQuestion 6.5: Create two arrays: (4, 1, 3) and (1, 2, 3). What will be the result of their addition?")
# Hint: Broadcasting rules apply from right to left on dimensions

# HARD
print("\n--- HARD ---")
print("\nQuestion 6.6: Explain why the following operation fails: (4, 4) array + (4, 2) array.")
# Hint: Check broadcasting rules - dimensions must be equal or one of them must be 1


# =============================================================================
# TOPIC 7: USEFUL FUNCTIONS
# =============================================================================

print("\n\n" + "="*60)
print("TOPIC 7: USEFUL FUNCTIONS")
print("="*60)

# EASY
print("\n--- EASY ---")
print("Question 7.1: Create an array of zeros with shape (3, 3).")
# Hint: Use np.zeros()

print("\nQuestion 7.2: Create an array of ones with shape (2, 4).")
# Hint: Use np.ones()

print("\nQuestion 7.3: Create an array filled with the value 7 of shape (2, 2, 2).")
# Hint: Use np.full()

# MEDIUM
print("\n--- MEDIUM ---")
print("\nQuestion 7.4: Create an array with 5 equally spaced values between 0 and 10.")
# Hint: Use np.linspace()

print("\nQuestion 7.5: Create an array with values from 0 to 15 with a step of 3.")
# Hint: Use np.arange()

print("\nQuestion 7.6: Create a 4x4 identity matrix.")
# Hint: Use np.eye()

# HARD
print("\n--- HARD ---")
print("\nQuestion 7.7: Create a function that generates a random matrix of given shape with values in a specified range, then returns both the matrix and its statistics (mean, std, min, max).")
# Hint: Use np.random functions and statistical functions


# =============================================================================
# TOPIC 8: AGGREGATION FUNCTIONS
# =============================================================================

print("\n\n" + "="*60)
print("TOPIC 8: AGGREGATION FUNCTIONS")
print("="*60)

# EASY
print("\n--- EASY ---")
print("Question 8.1: Create an array [1, 2, 3, 4, 5] and find its sum.")
# Hint: Use .sum() or np.sum()

print("\nQuestion 8.2: Create an array [10, 5, 8, 20, 3] and find the minimum and maximum values.")
# Hint: Use .min() and .max() methods

print("\nQuestion 8.3: Create an array [2, 4, 6, 8] and calculate its mean.")
# Hint: Use .mean() or np.mean()

# MEDIUM
print("\n--- MEDIUM ---")
print("\nQuestion 8.4: Create a 3x3 array and calculate the sum of each row.")
# Hint: Use axis parameter in sum function

print("\nQuestion 8.5: Create a 2D array and find the index of the maximum value in the flattened array.")
# Hint: Use .argmax() method

print("\nQuestion 8.6: Create a 3x4 array and calculate the standard deviation along axis 0 (rows).")
# Hint: Use axis parameter in std function

# HARD
print("\n--- HARD ---")
print("\nQuestion 8.7: Create a 3D array and calculate the mean along each axis, then compare the resulting shapes.")
# Hint: Use axis parameter from 0 to ndim-1


# =============================================================================
# TOPIC 9: FILTERING AND BOOLEAN OPERATIONS
# =============================================================================

print("\n\n" + "="*60)
print("TOPIC 9: FILTERING AND BOOLEAN OPERATIONS")
print("="*60)

# EASY
print("\n--- EASY ---")
print("Question 9.1: Create an array [1, 2, 3, 4, 5, 6] and filter elements greater than 3.")
# Hint: Use boolean indexing

print("\nQuestion 9.2: Create an array [10, 15, 8, 23, 4, 16, 40] and get elements that are even.")
# Hint: Use modulo operator % with boolean indexing

print("\nQuestion 9.3: Create a boolean condition for elements in [1, 2, 3, 4, 5] that are less than 4.")
# Hint: Compare the array with the value

# MEDIUM
print("\n--- MEDIUM ---")
print("\nQuestion 9.4: Create a 2D array and filter all elements that are between 5 and 15 (inclusive).")
# Hint: Use logical operators & (and), | (or) with parentheses

print("\nQuestion 9.5: Using np.where(), replace all negative values in an array with 0.")
# Hint: np.where(condition, value_if_true, value_if_false)

print("\nQuestion 9.6: Create an array and use boolean indexing to set all values greater than 10 to the value 99.")
# Hint: Assign values using boolean indexing

# HARD
print("\n--- HARD ---")
print("\nQuestion 9.7: Create a function that takes an array and a list of conditions, returning elements that satisfy all conditions.")
# Hint: Combine multiple boolean conditions using & (and) operator


# =============================================================================
# TOPIC 10: RANDOM NUMBERS
# =============================================================================

print("\n\n" + "="*60)
print("TOPIC 10: RANDOM NUMBERS")
print("="*60)

# EASY
print("\n--- EASY ---")
print("Question 10.1: Generate 5 random floats between 0 and 1.")
# Hint: Use np.random.random() or np.random.rand()

print("\nQuestion 10.2: Generate 10 random integers between 1 and 100.")
# Hint: Use np.random.randint()

print("\nQuestion 10.3: Set the random seed to 42, then generate 3 random numbers. Do it again and compare.")
# Hint: Use np.random.seed()

# MEDIUM
print("\n--- MEDIUM ---")
print("\nQuestion 10.4: Generate a 3x3 array of random floats between 5 and 15.")
# Hint: Use np.random.uniform() or scale random values

print("\nQuestion 10.5: Create a random array and shuffle its contents in place.")
# Hint: Use np.random.shuffle() or np.random.permutation()

print("\nQuestion 10.6: Randomly select 3 values from an existing array with replacement.")
# Hint: Use np.random.choice()

# HARD
print("\n--- HARD ---")
print("\nQuestion 10.7: Create a function that generates different types of random distributions (normal, uniform, binomial) with given parameters.")
# Hint: Use np.random.normal(), np.random.uniform(), np.random.binomial()


# =============================================================================
# TOPIC 11: SAVING AND LOADING ARRAYS
# =============================================================================

print("\n\n" + "="*60)
print("TOPIC 11: SAVING AND LOADING ARRAYS")
print("="*60)

# EASY
print("\n--- EASY ---")
print("Question 11.1: Save a 1D array [1, 2, 3, 4, 5] to a .npy file.")
# Hint: Use np.save()

print("\nQuestion 11.2: Load the saved array from the .npy file and print it.")
# Hint: Use np.load()

print("\nQuestion 11.3: Name the file format that NumPy uses for single array storage.")
# Hint: It ends with .npy

# MEDIUM
print("\n--- MEDIUM ---")
print("\nQuestion 11.4: Save multiple arrays with different names to a single file and load them back.")
# Hint: Use np.savez() or np.savez_compressed()

print("\nQuestion 11.5: Explain the difference between np.savez() and np.savez_compressed().")
# Hint: Consider file size and speed

# HARD
print("\n--- HARD ---")
print("\nQuestion 11.6: Create a function that saves arrays to a file with metadata (description, creation time) and loads them back with the metadata intact.")
# Hint: Use dictionary and savez functions


# =============================================================================
# TOPIC 12: DATA TYPES
# =============================================================================

print("\n\n" + "="*60)
print("TOPIC 12: DATA TYPES")
print("="*60)

# EASY
print("\n--- EASY ---")
print("Question 12.1: Create an integer array [1, 2, 3] with int16 data type and print its dtype.")
# Hint: Use dtype parameter in array creation

print("\nQuestion 12.2: Create an array [1.5, 2.7, 3.14] and convert it to int32 data type.")
# Hint: Use .astype() method

print("\nQuestion 12.3: What is the default dtype for float arrays?")
# Hint: Check dtype of regular float array

# MEDIUM
print("\n--- MEDIUM ---")
print("\nQuestion 12.4: Create an array with dtype float64 and find its memory usage in bytes.")
# Hint: Use .nbytes attribute

print("\nQuestion 12.5: Convert an array of floats to boolean, explaining what determines True vs False.")
# Hint: Consider what values convert to True vs False

print("\nQuestion 12.6: Create an array of strings [\"hello\", \"world\", \"numpy\"] with appropriate dtype.")
# Hint: Use dtype=np.str_ or dtype='<U' for Unicode strings

# HARD
print("\n--- HARD ---")
print("\nQuestion 12.7: Create an object array containing different data types (int, float, string, list) and explain performance implications.")
# Hint: Object arrays store references to Python objects