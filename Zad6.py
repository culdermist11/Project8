# Zadanie 6

import numpy as np

A = np.zeros((3, 3), dtype=int)
A[2, :] = 1
print(A)

B = np.zeros((3, 3), dtype=int)
B[1:, 1] = 1
print(B)

C = np.zeros((3, 3), dtype=int)
C[1:, :] = 1
print(C)

D = np.zeros((3, 3), dtype=int)
D[0:2, 0] = 1
D[0:2, 2] = 1
print(D)

E = np.zeros((3, 3), dtype=int)
E[1:, 1:] = 1
print(E)
