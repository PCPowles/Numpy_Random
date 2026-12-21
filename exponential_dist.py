# exponentail_dist.py

from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns

x = random.exponential(scale=2, size=(2,3))

# print(x)
'''
[[1.35144171 1.2817386  0.04176909]
 [5.62725578 2.98257315 4.11911493]]
'''

sns.displot(random.exponential(size=1000), kind="kde")
plt.show()
