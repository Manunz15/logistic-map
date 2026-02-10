import numpy as np

def logistic(r: float, x: float, p: int = 1) -> float:
    if p == 1:
        return r * x * (1 - x)
    
    else:
        xs: list = []
        for _ in range(p - 1):
            x = r * x * (1 - x)
            xs.append(x)
        return np.array(xs)
    
def find_period(r, x = 0.8, n = 10000, tol = 1e-14):
    orbit = []
    for _ in range(n):
        x = logistic(r, x)
    for _ in range(2000):
        x = logistic(r, x)
        orbit.append(x)
    orbit = np.array(orbit)

    for i in range(1, 10):
        p = 2**i
        if np.allclose(orbit[-p:], orbit[-2*p:-p], atol = tol):
            return p
        
    return None