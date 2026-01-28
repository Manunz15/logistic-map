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