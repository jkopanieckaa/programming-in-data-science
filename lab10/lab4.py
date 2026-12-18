# Utwórz przy pomocy list comprehension/operacji wektorowych trzy listy/wektory długości 8:
# • k: liczby całkowite od 1 do 8,
# • pierwiastek: pierwiastek kwadratowy z k zaokrąglony do 3 miejsc po przecinku
# (w Pythonie math.sqrt i round, w R funkcje sqrt i round),
# • nieparzysta: True/TRUE, jeśli k jest nieparzyste.
#
# Na podstawie tych obiektów:
# • Utwórz ramkę danych z kolumnami k, pierwiastek, nieparzysta.
# • Nadaj nazwy wierszom jako “w1”, “w2”, …, “w8”.
# • Wyświetl ramkę.
# • Wyświetl tylko te wiersze, w których k jest nieparzyste.
import numpy as np
import math
import pandas as pd

k = np.arange(1,9)
pierwiastek = [round(math.sqrt(x),3) for x in k]
nieparzysta = ['True' if x%2 != 0 else 'False' for x in k]

df = pd.DataFrame({
    'k': k,
    'pierwiastek': pierwiastek,
    'nieparzysta': nieparzysta
}, index = ['w1','w2','w3','w4','w5','w6','w7','w8'])

filtered_df = df[(df['nieparzysta'] == 'True')]
print(filtered_df)