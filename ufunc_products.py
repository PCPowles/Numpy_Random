# ufunc_products.py

import numpy as np

arr = np.array([1,2,3,4])

x = np.prod(arr)

print(x)
# 24


# =======================================================
# Find the product of the elements of two arrays:

arr1 = np.array([1,2,3,4])
arr2 = np.array([5,6,7,8])

newarr = np.prod([arr1, arr2])
print(newarr)
# 40320


# =======================================================
# Product Over an Axis
# If you specify axis=1, NumPy will return the product of each array.

arr1 = np.array([1,2,3,4])
arr2 = np.array([5,6,7,8])

newarr = np.prod([arr1, arr2], axis=1)
print(newarr)

# [  24 1680]


# =======================================================
# Cumulative Product

arr = np.array([5, 6, 7, 8])

newarr = np.cumprod(arr)

print(newarr)
# [   5   30  210 1680]