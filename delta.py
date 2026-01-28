import numpy as np
from tqdm import tqdm
from logistic import logistic

''' inizializzazione '''
points: int = int(5e7)
rs: np.ndarray = np.linspace(3.3, 3.6, points + 1)
e: float = 1 / np.sqrt(points)
X: np.ndarray = np.ones(points + 1) * 0.8
period: int = 2
n: int = 5
r_bif: list[float] = []

for i in tqdm(range(points)):
    X[i + 1] = logistic(rs[i], X[i])

''' cerco dove raddoppia il periodo dell'orbita e salvo il valore di r'''
for i in tqdm(range(points)):
    if period < 2**(n + 2) and i > np.sqrt(points) and abs(X[i + period] - X[i]) - abs(X[i + 2 * period] - X[i]) > e:
        r_bif.append(rs[i])
        period *= 2

delta: float = (r_bif[n] - r_bif[n - 1]) / (r_bif[n + 1] - r_bif[n])
print(f'delta = {delta} \n r = {r_bif}')