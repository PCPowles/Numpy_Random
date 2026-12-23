# ufunc_lcm.py
import numpy as np

num1 = 4
num2 = 6

x = np.lcm(num1, num2)

print("-- Least Common Multiple --")
print(x)

# -- Least Common Multiple --
# 12

# Finding LCM in Arrays
# To find the Lowest Common Multiple of all values in an array, you can use the reduce() method.

arr = np.array([3,6,9])

x = np.lcm.reduce(arr)

print(x)

