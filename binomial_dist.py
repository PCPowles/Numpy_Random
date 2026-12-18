# binomial_dist.py

from numpy import random
from matplotlib import pyplot as plt
import seaborn as sns

x = random.binomial(n=10, p=0.5, size=10)

print("== binomial dist: 10 tosses ==")
#print(x)

# =============================================

sns.displot(random.binomial(n=10, p=0.5, size=1000))
#plt.show()


# ==============================================
# Normal and Binomial Distribution

data = {
        "normal": random.normal(loc=50, scale=5, size=1000),
        "binomial": random.binomial(n=100, p=0.5, size=1000)
}

sns.displot(data, kind="kde")
plt.show()