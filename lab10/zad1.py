# Prowadzący wystawia ocenę z kolokwium na podstawie liczby punktów (od 0 do 100):
# poniżej 50 pkt – 2.0,
# od 50 do 59 pkt – 3.0,
# od 60 do 69 pkt – 3.5,
# od 70 do 79 pkt – 4.0,
# od 80 do 89 pkt – 4.5, 90 pkt i więcej – 5.0.
# Jeśli student oddał projekt w terminie, do wyniku doliczane jest 5 pkt,
# przy czym łączna liczba punktów nie może przekroczyć 100.
# Napisz program, który wyznacza ocenę.
# Podpowiedź: najpierw dolicz punkty za projekt, a dopiero potem wyznacz ocenę.

def wyznacznik_oceny(punkty, w_terminie):
    ocena = 0
    if w_terminie:
        punkty += 5

    if punkty > 100:
        punkty = 100

    if punkty < 50:
        ocena = 2
    elif 50 <= punkty <= 59:
        ocena = 3
    elif 60 <= punkty <= 69:
        ocena = 3.5
    elif 70 <= punkty <= 79:
        ocena = 4
    elif 80 <= punkty <= 89:
        ocena = 4.5
    elif punkty >= 90:
        ocena = 5

    return ocena

print(wyznacznik_oceny(98, True))
print(wyznacznik_oceny(50, False))