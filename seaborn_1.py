# seaborn_1.py
# Note: We will be using: sns.displot(arr, kind="kde") to visualize random distributions in this tutorial.

import matplotlib.pyplot as plt
import seaborn as sns
from numpy import random

sns.displot([0,1,2,3,4,5])
##plt.show()


# ==============================================
sns.displot([0,1,2,3,4,5], kind="kde")
##plt.show()


# ==============================================


x = random.normal(size=(2,3))
print("== normal distribution ==")
print(x)

for y in x:
    for z in y:
        print(z)



# ===============================================


x = random.normal(loc=1, scale=2, size=(2, 3))
print("====== random.normal 1, 2, (2,3) ==========")
print(x)


# =======================================================
# Note: The curve of a Normal Distribution is also known as the Bell Curve because of the bell-shaped curve.

sns.displot(random.normal(size=1000), kind="kde")
plt.show()


