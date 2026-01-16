# Zadanie 3

import matplotlib.pyplot as plt

czas = [0, 1, 2, 3, 4, 5]
predkosc = [0, 10, 25, 40, 50, 55]

plt.figure()
plt.scatter(czas, predkosc)
plt.xlabel('Czas')
plt.ylabel('Prędkość chwilowa')
plt.title('Zależność prędkości od czasu')
plt.show()
