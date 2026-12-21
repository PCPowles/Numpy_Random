# multinomial_dist.py

from numpy import random
x = random.multinomial(n=6, pvals=[1/6,1/6,1/6,1/6,1/6,1/6])

print(x)
'''
[0 1 2 1 2 0]
'''