# numpy_create_func.py

import numpy as np

def myadd(x, y):
    return (x + y)


myadd = np.frompyfunc(myadd, 2, 1)
print(myadd)

print(myadd([1,2,3,4],[5,6,7,8]))

print(type(np.add))
print(type(np.concatenate))

# Will produce Error
# print(type(np.blahblah))


# ============================

if type(np.add) == np.ufunc:
    print("add in a ufunc")
else:
    print("add is NOT a ufunc")
