# ufunc_differences
# https://www.w3schools.com/python/numpy/numpy_ufunc_differences.asp

import numpy as np
arr = np.array([10,15,25,5])

newarr = np.diff(arr)

print("==== Diffs. ====")
print(newarr)
# ==== Diffs. ====
# [  5  10 -20]

# Compute discrete difference of the following array twice:
# ========================================================

newarr = np.diff(arr, n=2)

print("==== Diffs. run through twice ====")
print(newarr)
# ==== Diffs. run through twice ====
# [  5 -30]




