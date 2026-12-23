# ufunc_gcd.py

import numpy as np

num1 = 6
num2 = 9

x = np.gcd(num1, num2)

print("--- GCD ---")
print(x)


# Finding GCD in Arrays
arr = np.array([20, 8, 32, 36, 16])

x = np.gcd.reduce(arr)

print("--  GCD from array   --")
print(x)
