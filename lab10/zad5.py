# Plik biegi.csv zawiera wyniki amatorskiego biegu na 10 km. Kolumny: numer, zawodnik, plec, wiek, czas_min (czas biegu w minutach). Separatorem kolumn jest przecinek.
# • Wczytaj plik do ramki danych. Wyświetl pierwsze 5 wierszy oraz liczbę wierszy i kolumn.
# • Dodaj kolumnę tempo – średni czas na 1 km (czas_min / 10), zaokrąglony do 2 miejsc po przecinku.
# • Dodaj kolumnę kategoria: “open”, jeśli zawodnik ma mniej niż 40 lat, w przeciwnym razie “weteran”.
# • Wybierz zawodników, którzy biegli w tempie szybszym niż 5 min/km (tempo < 5), posortuj ich rosnąco według czasu, wyświetl i podaj, ilu ich jest.
# • Zapisz ramkę z poprzedniego punktu do pliku Excel szybcy_biegacze.xlsx (bez numerów wierszy).
# Podpowiedź: przydatne są np.where() (Python) i ifelse() (R), a do zapisu to_excel() (Python) i write.xlsx() z pakietu openxlsx (R).


import pandas as pd

biegi = pd.read_csv('biegi.csv', sep = ",")

biegi['tempo'] = round(biegi['czas_min'] / 10, 2)
biegi['kategoria'] = ['open' if w < 40 else 'weteran' for w in biegi['wiek']]

filtered_biegi = biegi[biegi['tempo'] > 5].sort_values(by=['czas_min'], ascending=True)
print(filtered_biegi)
print(f'\nLiczba zawodników, którzy biegli w tempie szynszym niż 5min/km: {filtered_biegi.shape[0]}')

filtered_biegi.to_excel('szybcy_biegacze.xlsx', index = False)