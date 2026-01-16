# Zadanie 2

import matplotlib.pyplot as plt

kategorie = ['Audi', 'Bmw', 'Mercedes', 'Opel']
sprzedaz = [120, 90, 60, 30]

plt.figure()
plt.pie(sprzedaz, labels=kategorie, autopct='%1.1f%%')
plt.title('Procentowy udział kategorii w sprzedaży')
plt.show()
