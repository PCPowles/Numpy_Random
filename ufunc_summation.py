# ufunc_summation.py


# ADD ======================
# Add the values in arr1 to the values in arr2:
import numpy as np

arr1 = np.array([1,2,3])
arr2 = np.array([1,2,3])

newarr = np.add(arr1, arr2)

print(newarr)
# [2 4 6]


# SUM ======================
# Sum the values in arr1 and the values in arr2:
newarr=""

arr1 = np.array([1,2,3])
arr2 = np.array([1,2,3])

newarr = np.sum([arr1, arr2])

print(newarr)
# 12


# Summation Over an Axis
# ===========================

arr1 = np.array([1,2,3])
arr2 = np.array([1,2,3])

newarr = np.sum([arr1, arr2], axis=1)
print(newarr)
# [6 6]


# Cumulative Sum ==================================
# Perform cummulative summation in the following array:

arr = np.array([1,2,3,4])

newarr = np.cumsum([arr])
print(newarr)
# [ 1  3  6 10]





