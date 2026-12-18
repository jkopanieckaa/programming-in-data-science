# Napisz program, który:
# Tworzy listę/wektor liczb całkowitych od 1 do 40.
# Przechodzi po tej liście/wektorze za pomocą pętli for.
# Dla każdej liczby sprawdza:
# • czy jest podzielna przez 3,
# • czy jest parzysta,
# • czy jest podzielna przez 7.
#
# Sumuje osobno liczby podzielne przez 3 i parzyste oraz osobno liczby podzielne przez 3 i nieparzyste.
# Dodatkowo liczy, ile liczb jest podzielnych przez 7.
# Na końcu wyświetla obie sumy i licznik w czytelnej formie tekstowej.
# Podpowiedź: licznik to też zmienna, którą przed pętlą ustawiasz na 0 i zwiększasz o 1.
import numpy as np

wektor = np.arange(1,41)
podzielne_3_i_2_sum = 0
podzielne_3_sum = 0
podzielne_7_count = 0

for w in wektor:
    if w % 3 == 0 and w % 2 == 0:
        podzielne_3_i_2_sum += w
    elif w % 3 == 0:
        podzielne_3_sum += w

    if w % 7 == 0:
        podzielne_7_count += 1

print(f"Suma liczb parzystych podzielnych przez 3: {podzielne_3_i_2_sum}")
print(f'Suma liczb nieparzystych podzielnych przez 3: {podzielne_3_sum}')
print(f'Liczba liczb podzielnych przez 7: {podzielne_7_count}')