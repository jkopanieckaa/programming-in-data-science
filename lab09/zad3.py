# zadanie 3
# Napisz własną funkcję opis_pogody, która przyjmuje dwa argumenty:
# • temperatura (liczba całkowita, w stopniach Celsjusza),
# • padaDeszcz (wartość logiczna).
#
# Funkcja zwraca komunikat tekstowy:
# • jeśli temperatura < 0 → "mróz",
# • jeśli temperatura jest w przedziale obustronnie zamkniętym 0, 15  i padaDeszcz jest prawdą → "chłodno i deszczowo",
# • jeśli temperatura jest w przedziale obustronnie zamkniętym 0, 15 i padaDeszcz jest fałszem → "chłodno, ale sucho",
# • jeśli temperatura > 15 i padaDeszcz jest prawdą → "ciepło, ale deszczowo",
# • jeśli temperatura > 15 i padaDeszcz jest fałszem → "ciepło i słonecznie".
# Zaimplementuj przy użyciu zagnieżdżonych if-ów oraz operatorów logicznych.
#
# Sprawdź działanie na co najmniej pięciu zestawach danych.

def opis_pogody(temperatura, padaDeszcz):
    if temperatura < 0:
        return "mróz"

    if temperatura >= 0 and temperatura <= 15:
        if padaDeszcz:
            return "chłodno i deszczowo"
        else:
            return 'chłodno, ale sucho'

    if temperatura > 15:
        if padaDeszcz:
            return "ciepło, ale deszczowo"
        else:
            return "ciepło i słonecznie"

print(opis_pogody(-5, True))
print(opis_pogody(10, True))
print(opis_pogody(10, False))
print(opis_pogody(20, True))
print(opis_pogody(20, False))