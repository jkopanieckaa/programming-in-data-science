# zadanie 1
# Firma kurierska wycenia paczki: do 2 kg – 15 zł, od 2 do 10 kg – 25 zł, powyżej 10 kg – 50 zł.
# Jeśli paczka jest "priorytetowa", doliczane jest 10% do ceny końcowej. Napisz program wyliczający koszt.
# Posługuj się zmiennymi waga (typ liczbowy) i priorytet (zmienna logiczna).

def wycena_paczki(waga, priorytet = False):
    cena = 0
    if waga <= 2:
        cena = 15
    elif  2 < waga <= 10:
        cena = 25
    elif waga > 10:
        cena = 50

    if priorytet:
        cena += 0.1 * cena

    return cena


print(wycena_paczki(23, True))
print(wycena_paczki(6))
print(wycena_paczki(2, True))
