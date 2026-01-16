# Zadanie 7

import numpy as np

def ramka_5x5():
    M = np.zeros((5, 5), dtype=int)
    M[0, :] = 1
    M[-1, :] = 1
    M[:, 0] = 1
    M[:, -1] = 1
    return M

def odwroc(M):
    return 1 - M

macierz = ramka_5x5()
print(macierz)
print(odwroc(macierz))
