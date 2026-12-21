# random_dist.py
# Data Distribution 
# Probability Density Function: A function that describes a continuous probability. i.e. probability of all values in an array.
# The sum of all probability numbers should be 1.
# 9 --> 0%

from numpy import random

x = random.choice([3, 5, 7, 9], p=[0.1, 0.3, 0.6, 0.0], size=(100))

print("== Density ==")
print(x)
'''
== Density ==
[7 5 7 7 7 5 7 7 7 5 7 7 7 7 7 3 7 7 7 7 7 7 7 3 3 7 7 7 5 7 7 7 7 5 5 7 7
 7 7 7 5 7 5 7 7 7 5 7 7 3 7 5 7 3 7 7 7 5 7 5 5 7 3 5 7 7 3 5 7 7 7 5 7 7
 5 7 7 7 7 3 7 5 3 7 7 7 7 3 3 7 5 7 5 7 5 7 7 5 7 7]

'''

# /////////////////////////////////////////////////////////////////////////////////////////
# Same example as above, but return a 2-D array with 3 rows, each containing 5 values.

x = random.choice([3, 5, 7, 9], p=[0.1, 0.3, 0.6, 0.0], size=(3, 5))


print("Return a 2-D array with 3 rows, each containing 5 values.")
print(x)

for y in x:
    for z in y:
        print(z)