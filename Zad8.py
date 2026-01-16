# Zadanie 8

import numpy as np

M = np.random.randint(0, 50, (5, 5))

wieksze_20 = M[M > 20]
liczba = wieksze_20.size
srednia = M.mean()

print(M)
print("Elementy > 20:", wieksze_20)
print("Liczba elementów > 20:", liczba)
print("Średnia:", srednia)

