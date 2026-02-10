import numpy as np
from logistic import logistic
import matplotlib.pyplot as plt

''' inizializzazione '''
points: int = int(1e7)
e: float = 100 / points
rs: np.ndarray = np.linspace(3, 3.6, points + 1)
X: np.ndarray = np.ones(points + 1) * 0.8
period: int = 2

for i in range(points):
    X[i + 1] = logistic(rs[i], X[i])

''' cerco dove le orbite toccano il valor di 1/2 '''

condition: bool = abs(X - 0.5) < e
cond_i: np.ndarray = np.where(abs(X - 0.5) < e)[0]
delta_i: list = []
deltas: list = []

for i in range(len(cond_i) - 1):
    index: int = cond_i[i]
    next_index: int = cond_i[i+1]

    ''' controllo dove x_n e x_{n+p} (il punto dopo sul braccio) sono entrambi sopra o sotto 1/2,
        se non è così tra loro due c'è 1/2 (calcolo Delta) '''
    if index + period == next_index and (X[index] - 0.5) * (X[next_index] - 0.5) <= 0:
        delta_i.append(index)
        deltas.append(min(abs(0.5 - logistic(rs[index], 0.5, period))))
        period *= 2

alphas: list[float] = []
for i in range(len(deltas) - 1):
    alphas.append(deltas[i] / deltas[i + 1])
print(f'alpha = {alphas[-1]}')

plt.scatter(range(1, len(deltas)), alphas, label = 'Estimations')
plt.plot([1, len(alphas)], [2.50102] * 2, '--', c = 'red', label = 'Real value')
plt.xlabel(r'$n$')
plt.ylabel(r'$\alpha_n$')
plt.legend(frameon = False)
plt.show()