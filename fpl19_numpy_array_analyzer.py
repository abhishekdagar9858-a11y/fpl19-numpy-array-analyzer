# FPL19: NumPy Array Analyzer
# Name: Abhishek Dagar | Roll No: 2601730121
# Lab 4 - Programming for Problem-solving using Python (CSE101-2)

import numpy as np

# Read input: first line is n, second line has n space-separated integers
n = int(input())
numbers = list(map(int, input().split()))

# Create a NumPy array
arr = np.array(numbers[:n])

# Maximum, minimum and mean
print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))
print("Mean: {:.2f}".format(np.mean(arr)))

# Elements at indices 1, 3, 5, ... using slicing
print("Elements at indices 1, 3, 5, ...:", arr[1::2])

# Add 5 to every element using a vectorized operation
print("Array after adding 5:", arr + 5)
