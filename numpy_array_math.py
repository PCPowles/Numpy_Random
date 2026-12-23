# numpy_array_math.py
# 

# Math on Whole Arrays
# With a Python list, you need a loop to add 1 to every value.

import numpy as np

arr = np.array([1,2,3,4])

print("===========================================================================")
print("--- arr ---")
print(arr)

print("--- arr + 1 ---")
print(arr + 1)

'''
--- arr ---
[1 2 3 4]
--- arr + 1 ---
[2 3 4 5]
'''

#==================================================================
# All operators work the same way

arr = np.array([1,2,3,4])

print("======================= All operators work the same way ============================================")
print("--- arr ---")
print(arr)

print("arr - 1")
print(arr - 1)

print("arr * 10")
print(arr * 10)

print("arr / 2")
print(arr / 2)

print("arr ** 2")
print (arr ** 2)







# Add a row of values to every row:
# import numpy as np

arr = np.array([[1,2,3],[4,5,6]])

row = np.array([10, 20, 30])

print("===========================================================================")
print("--- arr ---")
print(arr)

print("--- row ---")
print(row)

print("--- arr + row ---")
print(arr + row)
# Add a row of values to every row:
# [[11 22 33]
#  [14 25 36]]


# Math Between Two Arrays
# When two arrays have the same shape, the operator works on the elements at the same position:
# =================================================================================================

a = np.array([1, 2, 3])
b = np.array([10, 20, 30])

print("=======  a+b  =========")
print(a)
print(b)
print(a+b)



# ===========================================================================
# Add to Every Column





