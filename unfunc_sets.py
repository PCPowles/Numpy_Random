# unfunc_sets

import numpy as np

arr = np.array([1,1,1,2,3,4,5,5,6,7])

x = np.unique(arr)

print("-- repeated values to a set --")
print(x)
# -- repeated values to a set --
# [1 2 3 4 5 6 7]

#=================================================================


arr1 = np.array([1,2,3,4])
arr2 = np.array([5,6,7,8])

newarr = np.union1d(arr1, arr2)

print("=== union1d ===")
print(newarr)


#============ intersection ========================================
# Note: the intersect1d() method takes an optional argument assume_unique, 
# which if set to True can speed up computation. It should always be set to True when dealing with sets.

arr1 = np.array([1,2,3,4])
arr2 = np.array([3,4,5,6])

newarr = np.intersect1d(arr1, arr2, assume_unique=True)

print("--- intersection 1d ---")
print(newarr)


# Finding Difference
# To find only the values in the first set that is 
# NOT present in the seconds set, use the setdiff1d() method.

arr1 = np.array([1,2,3,4])
arr2 = np.array([3,4,5,6])

newarr = np.setdiff1d(arr1, arr2, assume_unique=True)

print("--- diffs 1d ---")
print(newarr)
# [1 2]

newarr = np.setdiff1d(arr2, arr1, assume_unique=True)
print(newarr)
# [5 6]


# ========================================================================================
# Finding Symmetric Difference
# To find only the values that are NOT present in BOTH sets, use the setxor1d() method.

set1 = np.array([1, 2, 3, 4])
set2 = np.array([3, 4, 5, 6])

newarr = np.setxor1d(set1, set2, assume_unique=True)

print("--- XOR - values that are diffs between the 2 sets---")
print(newarr)


















