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
print("=== + ===")
print(a + b)
print("=== * ===")
print(a * b)




# Arrays Are Not Lists
# Python lists do not work like this. Multiplying a list by 2 repeats the list:


mylist = [1,2,3]
arr = np.array([1,2,3])

print("==============================")
print("==============================")

print("python list * 2")
print(mylist * 2)


print("numpy array * 2")
print(arr * 2)


# Division
# =============================

arr = np.array([1,2,3,4])

print("==============================")
print("==============================")

print("arr / 2")
print(arr / 2)

print("arr // 2")
print(arr // 2)

print("arr % 2")
print(arr % 2)

# Comparison Operators
# Comparison operators also work on every element. 
# They return an array of True and False values:



arr = np.array([1,2,3,4])

print("==============================")
print("==============================")

print("arr > 2")
print(arr > 2)

# print("mylist > 2")
# print(mylist > 2)




# Math Functions
# NumPy also has functions that work on every element, like sqrt() for the square root:

arr = np.array([1, 4, 9])

print("==============================")
print("==============================")
print("np.sqrt(arr)")
print(np.sqrt(arr))



# ========================================================================
# The Shapes Must Fit
# Math between two arrays only works when their shapes fit together:


a = np.array([1,2,3])
b = np.array([1,2])

# Error
print(a + b)

# numpy_array_math.py", line 167, in <module>
#     print(a + b)
#           ~~^~~
# ValueError: operands could not be broadcast together with shapes (3,) (2,)




























# ===========================================================================
# Add to Every Column





