# poisson_dist.py
# Poisson Distribution

from numpy import random

x = random.poisson(lam=2, size=10)

print("==== poisson dist. ====")
print(x)


# ===================================
# visual representation

import matplotlib.pyplot as plt
import seaborn as sns

sns.displot(random.poisson(lam=2, size=1000))
plt.show()


# ===  normal dist. vs poisson ===============

data = {
    "normal" : random.normal(loc=50, scale=7, size=1000),
    "poisson" : random.poisson(lam=50, size=1000)

}

sns.displot(data, kind="kde")
plt.show()




# ===  binomial dist. vs poisson ===============

data = {
    "binomial": random.binomial(n=1000, p=0.01, size=1000),
    "poisson": random.poisson(lam=10, size=1000)
}

sns.displot(data, kind="kde")
plt.show()


