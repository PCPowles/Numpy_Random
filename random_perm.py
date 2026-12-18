# random_perm.py
# Random Permutations

from numpy import random
import numpy as np

arr = np.array([1,2,3,4,5])

random.shuffle(arr)

print("== shuffled ==")
print(arr)
'''
== shuffled ==
[5 3 4 1 2]

The shuffle() method makes changes to the original array.

'''

# ==================================

arr = np.array([1,2,3,4,5])
print("== arr base ==")
print(arr)

print("== arr random permutation ==")
print(random.permutation(arr))


