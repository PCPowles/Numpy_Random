# logistic_dist.py

from numpy import random

import matplotlib.pyplot as plt
import seaborn as sns



x = random.logistic(loc=1, scale=2, size=(2,3))

print(x)
'''
[[ 5.67730917  3.87898441  1.47396992]
 [-1.34812668 -2.18249615 -1.98754611]]
'''


# ====================================

sns.displot(random.logistic(size=1000), kind ="kde")
# plt.show()


data = {
    "normal": random.normal(scale=2, size=1000),
    "logistic":random.logistic(size=1000)
}

sns.displot(data, kind="kde")
plt.show()

