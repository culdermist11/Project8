# Zadanie 5

import numpy as np

tab4_2d = np.random.randint(0, 100, (5, 5))

print("Macierz 5x5:")
print(tab4_2d)

print("Największy element:", tab4_2d.max())
print("Najmniejszy element:", tab4_2d.min())

print("Największe wartości w wierszach:")
print(tab4_2d.max(axis=1))

print("Największe wartości w kolumnach:")
print(tab4_2d.max(axis=0))

print("Suma wartości w wierszach:")
print(tab4_2d.sum(axis=1))
