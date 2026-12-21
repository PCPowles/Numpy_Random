# uniform_distribution.py

from numpy import random
import seaborn as sns
import matplotlib.pyplot as plt

# x = random.uniform(size=1000)

sns.displot(random.uniform(size=1000), kind="kde")

plt.show()


