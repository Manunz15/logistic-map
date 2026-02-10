from logistic import find_period
import matplotlib.pyplot as plt
from tqdm import tqdm

''' inizializzazione '''
def find_bifurcation(target_p, r_min, r_max, tol = 1e-12):
    while (r_max - r_min) > tol:
        rm = (r_max + r_min) / 2
        p = find_period(rm, n = 1000000)
        if p is None or p > target_p:
            r_max = rm
        else:
            r_min = rm

    if p is not None:
        return (r_max + r_min) / 2

''' calcolo punti di biforcazione e delta'''
r_bif = [3]
for i in tqdm(range(1, 10)):  
    r_bif.append(find_bifurcation(2**i, r_bif[-1], 3.6))

deltas: list[float] = []
for n in range(3, len(r_bif)):
    deltas.append((r_bif[n - 1] - r_bif[n - 2]) / (r_bif[n] - r_bif[n - 1]))
print(f'delta = {deltas[-1]}')

plt.scatter(range(3, len(r_bif)), deltas, label = 'Estimations')
plt.plot([1, len(r_bif) - 1], [4.669201609103] * 2, '--', c = 'red', label = 'Real value')
plt.xlabel(r'$n$')
plt.ylabel(r'$\delta_n$')
plt.legend(frameon = False)
plt.show()