# rounding_decimals

import numpy as np

#=============================
# truncation

arr = np.trunc([-3.166666, 3.666667])

print(arr)
#[-3.  3.]




#=============================
# rounding
# <<-- 2 decimal places
arr = np.round(3.16666, 2)  
print(arr)
# 3.17

# <<-- A value that is exactly halfway, like 2.5, is rounded to the nearest even number:
arr = np.round([1.5, 2.5, 3.5]) 
print(arr)
# [2. 2. 4.]




#=============================
# floor
# The floor() function rounds off decimal to nearest lower integer.

arr = np.floor([-3.1666, 3.6667])
print(arr)
# [-4.  3.]





#=============================
# ceil
# The ceil() function rounds off decimal to nearest upper integer.

arr = np.ceil([-3.1666, 3.6667])
print(arr)
# [-3.  4.]









