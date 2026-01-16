# Zadanie 1

import matplotlib.pyplot as plt

kategorie = ['Audi', 'Bmw', 'Mercedes', 'Opel']
sprzedaz = [120, 90, 60, 30]

plt.figure()
plt.bar(kategorie, sprzedaz)
plt.xlabel('Kategoria')
plt.ylabel('Liczba sprzedanych samochodów')
plt.title('Sprzedaż samochodów według kategorii')
plt.show()
