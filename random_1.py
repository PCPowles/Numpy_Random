# random.py
# //////////////////////////////
# Generate a random integer from 0 to 100:

from numpy import random

x = random.randint(100)

print("== random integer ==")
print(x)

# //////////////////////////////////
# random float between 0 and 1.

x = random.rand()

print("== random float between 0 and 1 ==")
print(x)


# /////////////////////////////////
# Generate a 1-D array containing 5 random integers from 0 to 100:

x = random.randint(100, size = (5))

print("Generate a 1-D array containing 5 random integers from 0 to 100:")
print(x)

for y in x:
    print(y)


# ////////////////////////////////////////
# Generate a 2-D array with 3 rows, each row containing 5 random integers from 0 to 100:

x = random.randint(100, size=(3, 5))

print("Generate a 2-D array with 3 rows, each row containing 5 random integers from 0 to 100:")
print(x)

for y in x:
    for z in y:
        print(z)

# ///////////////////////////////////////////////////////
'''
Floats
The rand() method also allows you to specify the shape of the array.

Generate a 1-D array containing 5 random floats:
'''

x = random.rand(5)

print("Generate a 1-D array containing 5 random floats")
print(x)

for y in x:
    print(y)


# ===================================
# Generate a 2-D array with 3 rows, each row containing 5 random numbers:

x = random.rand(3, 5)

print("Generate a 2-D array with 3 rows, each row containing 5 random numbers")
print(x)

for y in x:
    for z in y:
        print(z)


# ===================================
# Generate Random Number From Array

x = random.choice([3,5,7,9])

print("Generate a 2-D array with 3 rows, each row containing 5 random numbers")
print(x)


# //////////////////////////////////////////////
# Generate a 2-D array 
# that consists of the values in the array parameter (3, 5, 7, and 9):

x = random.choice([3,5,7,9], size=(3, 5))

print("Generate a 2-D array that consists of the values in the array parameter (3, 5, 7, and 9):")
print(x)

for y in x:
    for z in y:
        print(z)







