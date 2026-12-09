# Napisz program, który: Tworzy listę/wektor liczb całkowitych od 5 do 35.
# Przechodzi po tej liście/wektorze za pomocą pętli for.
# Dla każdej liczby sprawdza:
# • czy jest podzielna przez 5,
# • czy jest większa niż 20.

# Sumuje osobno liczby, które są podzielne przez 5 i ≤ 20, oraz osobno liczby podzielne przez 5 i większe od 20.
# Na końcu wyświetla obie sumy w czytelnej formie tekstowej.

# Podpowiedź: zainicjuj dwie zmienne sumujące z wartościami 0 przed pętlą.

import numpy as np

lista = np.arange(5,36,1)

sum_mniejsze_20 = 0
sum_wieksze_20 = 0

for x in lista:
    if x%5 == 0 and x <= 20:
        sum_mniejsze_20 += x
    elif x%5 == 0 and x > 20:
        sum_wieksze_20 += x

print(f"Suma liczb podzilenych przez 5 i mniejszych lub równych od 20: {sum_mniejsze_20}")
print(f"Suma liczb podzielnych przez 5 i woekszych od 20: {sum_wieksze_20}")
