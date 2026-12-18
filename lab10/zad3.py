# zadanie 3
#
# Napisz funkcję, która przyjmuje dwa argumenty:
# • poziom (poziom naładowania baterii telefonu w procentach, liczba całkowita),
# • ladowanie (wartość logiczna – czy telefon jest podłączony do ładowarki).
#
# Funkcja zwraca komunikat tekstowy:
# • jeśli poziom < 0 lub poziom > 100 → “nieprawidłowy poziom”,
# • jeśli poziom jest w przedziale
#  i ladowanie jest prawdą → “niski poziom, trwa ładowanie”,
# • jeśli poziom jest w przedziale
#  i ladowanie jest fałszem → “podłącz ładowarkę”,
# • jeśli poziom jest w przedziale
#  → “poziom wystarczający” (niezależnie od ładowania),
# • jeśli poziom > 80 i ladowanie jest prawdą → “prawie pełna, można odłączyć”,
# • jeśli poziom > 80 i ladowanie jest fałszem → “bateria naładowana”.
#
# Zaimplementuj przy użyciu zagnieżdżonych if-ów oraz operatorów logicznych.
# Sprawdź działanie na co najmniej sześciu zestawach danych.

def poziom_ladowania(poziom,ladowanie):
    if poziom < 0 or poziom > 100:
        return ('Nieprawidłowy poziom')
    elif 0 <= poziom <= 20:
        if ladowanie:
            return ('Niski poziom, trwa ładowanie')
        else:
            return('Podłącz ładowarkę')
    elif 20 < poziom <= 80:
        return('Poziom wystarczający')
    elif poziom > 80:
        if ladowanie:
            return('Prawie pełna, można odłączyć')
        else:
            return("Bateria naładowana")

print(poziom_ladowania(20,True))
print(poziom_ladowania(88,True))
print(poziom_ladowania(5,False))
print(poziom_ladowania(28,True))
print(poziom_ladowania(110,False))
print(poziom_ladowania(95,False))