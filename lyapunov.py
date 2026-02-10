import numpy as np
import matplotlib.pyplot as plt
from logistic import logistic

''' inizializzazione '''
points: int = 1000000
x = 1e-5
rs: np.ndarray = np.linspace(0, 4, points)
n: int = 1000
lambdas: np.ndarray = np.zeros(points)

''' faccio evolvere il sistema per n step e ne calcolo la derivata prima'''
for i in range(n):
    x = logistic(rs, x)
    lambdas += np.log(np.abs(rs - 2 * rs * x)) / n

plt.plot(rs, lambdas)
plt.xlabel(r'$r$')
plt.ylabel(r'$\lambda$')
plt.xlim(1, 4)
plt.grid()
plt.show()