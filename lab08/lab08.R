library(readr)
#Zadanie 1
#Wczytaj plik pracownicy.csv do obiektu DataFrame/tibble. Wyświetl całość danych.

pracownicy <- read.csv('pracownicy.csv')
pracownicy

# Zadanie 2
# Wczytaj plik miasta.csv i ustaw kolumnę ‘city’ jako indeks/rownames.

miasta <- read.csv('miasta.csv', row.names = 'city')
miasta

# Zadanie 3
# Wczytaj plik penguins.csv, ale tylko pierwsze 2 rekordy (argument nrows).

penguins = read.csv('penguins.csv', nrows = 2)
penguins

# Zadanie 4
# Wczytaj arkusz ‘sprzedaz’ z pliku dane_sprzedaz.xlsx i policz sumę sprzedaży.
# Podpowiedź: sprawdź w opisach funkcji, jakim argumentem wybrać arkusz.

library(readxl)
df = read_excel('dane_sprzedaz.xlsx', sheet = 'sprzedaz')
sum(df$sprzedaz)

# Zadanie 5
# Wczytaj plik oceny.csv, wyświetl tylko kolumny student oraz math

oceny <- read.csv('oceny.csv')
oceny[,c('student', 'math')]  

# Zadanie 6
# Wczytaj plik oceny_szkolne.xlsx, arkusz ‘wiosna’, bez konwersji kolumn na typy (argument col_types w R, dtype w Python). 
# Wszystkie kolumny mają być traktowane jako tekstowe.

oceny_szkolne <- read_excel('oceny_szkolne.xlsx', sheet = 'wiosna', col_types = 'text')
oceny_szkolne
sapply(oceny_szkolne, typeof)

# Zadanie 7 
# Wczytaj plik raport_roczny.xlsx i połącz dane z obu arkuszy: przychody i koszty.
# Podpowiedź - użyj w obu językach funkcji merge po kolumnie id.

przychody <- read_excel('raport_roczny.xlsx', sheet = 'przychody')
koszty <- read_excel('raport_roczny.xlsx', sheet = 'koszty')

df <- merge.data.frame(przychody,koszty,by = 'id')
df

# Zadanie 8
# Wczytaj plik penguins2.csv z własnym separatorem (‘;’), załóżmy, że taki plik ma separator średnikowy.

penguins2 <- read.csv('penguins2.csv', sep = ';')
penguins2

# Zadanie 9
# Wczytaj plik miasta.csv z wyłączonym automatycznym rozpoznawaniem nagłówków (header=None w Python, header=FALSE w R); 
# pierwszy wiersz potraktuj jako zwykłe dane.

miasta = read.csv('miasta.csv', header = FALSE)
miasta

# Zadanie 10
# Mając plik sprzedaz_dane.xlsx, który zawiera dane sprzedażowe w arkuszu “2024_Q1”. 
# Pierwsze dwa wiersze to opisy meta (nie nagłówki kolumn), a dane zaczynają się dopiero od trzeciego wiersza. 
# W arkuszu występują też puste wiersze na końcu, które należy pominąć.
# 
# Twoim zadaniem jest:
# Wczytać dane z arkusza “2024_Q1” do ramki danych.

# Użyć odpowiednich parametrów funkcji wczytującej, aby:
# określić, który arkusz ma zostać wczytany,
# pominąć dwa pierwsze wiersze,
# traktować puste komórki jako wartości NaN/NA (Python/R)

# Wyświetlić pierwsze 5 wierszy danych po wczytaniu.
# Zapisz wczytane dane do nowego pliku Excel o nazwie “mój plik z Python.xlsx” (Python) lub “mój plik z R.xlsx” (R).

q1_2024 <- read_excel('sprzedaz_dane.xlsx', sheet = '2024_Q1', skip = 2, na = c('','NA'))
head(q1_2024,5)
