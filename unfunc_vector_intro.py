# unfunc_vector_intro.py

x = [1,2,3,4]
y = [4,5,6,7]
z = []

for i, j in zip(x, y):
    print("x= :", i)
    print("y= :", j)
    z.append(i + j)
    print("z= :", z)

print(z)


#============================================

import numpy as np

zz = np.add(x, y)
print(zz)