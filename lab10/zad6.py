# Plik biblioteka.xlsx zawiera dwa arkusze:
# • ksiazki – kolumny id_ksiazki, tytul, gatunek, rok_wydania,
# • wypozyczenia – kolumny id_ksiazki, liczba_wypozyczen, liczba_rezerwacji (dane za 2026 r.).

# Wykonaj polecenia:
# • Wczytaj oba arkusze do osobnych ramek danych i połącz je w jedną ramkę po kolumnie id_ksiazki.
# • Dodaj kolumnę wiek_ksiazki = 2026 − rok_wydania.
# • Dodaj kolumnę popularnosc: “wysoka”, jeśli liczba wypożyczeń wynosi co najmniej 40, “średnia”, jeśli wynosi od 15 do 39, w przeciwnym razie “niska”.
# • Policz, ile książek ma każdy poziom popularności.
# • Wybierz kryminały i posortuj je malejąco według liczby wypożyczeń. Wyświetl kolumny tytul, liczba_wypozyczen, popularnosc.
# • Zapisz całą połączoną ramkę (z nowymi kolumnami) do pliku Excel biblioteka_wynik.xlsx (bez numerów wierszy).
# Podpowiedź: do łączenia ramek użyj funkcji merge (w obu językach), a do trzech poziomów popularności – zagnieżdżonych np.where() / ifelse().


import pandas as pd

ksiazki = pd.read_excel('biblioteka.xlsx', sheet_name = 'ksiazki')
wypozyczenia = pd.read_excel('biblioteka.xlsx', sheet_name = 'wypozyczenia')

biblioteka = pd.merge(ksiazki, wypozyczenia, on = 'id_ksiazki')

biblioteka['wiek_ksiazek'] = 2026 - biblioteka['rok_wydania']
biblioteka['popularnosc'] = ['wysoka' if x >= 40 else 'średnia' if 15 <= x < 39 else 'niska' for x in biblioteka['liczba_wypozyczen']]

wysoka = 0
niska = 0
srednia = 0

for x in biblioteka['popularnosc']:
    if x == 'wysoka':
        wysoka += 1
    elif x == 'niska':
        niska += 1
    else:
        srednia += 1

print(f'Liczba książek z wysoką popularnością: {wysoka}')
print(f'Liczba książek z niską popularnością: {niska}')
print(f'Liczba książek z średnią popularnością: {srednia}')


kryminaly = biblioteka[biblioteka['gatunek'] == 'kryminał'].sort_values(by='liczba_wypozyczen', ascending = False)
kryminaly = kryminaly [['tytul','liczba_wypozyczen','popularnosc']]

kryminaly.to_excel('biblioteka_wyniki.xlsx', index = False)