import numpy as np
import matplotlib.pyplot as plt
from logistic import logistic
    
###########################################
points: int = int(1e6)
rs: np.ndarray = np.linspace(1, 4, points + 1)
X: np.ndarray = np.ones(points + 1) * 0.8

for i in range(points):
    X[i + 1] = logistic(rs[i], X[i])

###########################################

plt.plot(rs, X, '^', color = 'black', markersize = 0.02)
plt.xlabel(r'$r$')
plt.ylabel(r'$x^*$')
plt.xlim(3, 4)
plt.ylim(0, 1)
plt.show()