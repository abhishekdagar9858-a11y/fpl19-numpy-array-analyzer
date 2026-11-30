# FPL19: NumPy Array Analyzer

**Name:** Abhishek Dagar
**Roll No:** 2601730121
**Course:** Programming for Problem-solving using Python 2 (CSE101-2) — Lab 4

## Aim

Write a complete Python program that reads a list of integers and creates a NumPy array. The program:

- Displays the maximum, minimum and mean.
- Displays the elements at indices 1, 3, 5, ... using slicing.
- Adds 5 to every element using a vectorized operation and displays the resulting array.
- Displays the mean with exactly two decimal places.

**Input format:** The first line contains `n`. The second line contains `n` space-separated integers. (2 ≤ n ≤ 100)

**Program file:** `fpl19_numpy_array_analyzer.py`

## Program

```python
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
```

## Sample Input / Output

### Sample 1

**Input:**
```
5
10 20 30 40 50
```

**Output:**
```
Maximum: 50
Minimum: 10
Mean: 30.00
Elements at indices 1, 3, 5, ...: [20 40]
Array after adding 5: [15 25 35 45 55]
```

### Sample 2 (contains negative numbers and zero)

**Input:**
```
6
-10 0 5 -3 8 12
```

**Output:**
```
Maximum: 12
Minimum: -10
Mean: 2.00
Elements at indices 1, 3, 5, ...: [ 0 -3 12]
Array after adding 5: [-5  5 10  2 13 17]
```

### Sample 3

**Input:**
```
4
7 3 9 1
```

**Output:**
```
Maximum: 9
Minimum: 1
Mean: 5.00
Elements at indices 1, 3, 5, ...: [3 1]
Array after adding 5: [12  8 14  6]
```

## How to Run

```
python fpl19_numpy_array_analyzer.py
```

Requires Python 3 with NumPy installed (`pip install numpy`).
