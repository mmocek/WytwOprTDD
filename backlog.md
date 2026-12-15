# Backlog – Kalkulator programistyczny

## Must-have

### [x] US-01: Dodawanie liczb całkowitych
Jako programista chcę dodawać dwie liczby całkowite, aby wykonywać podstawowe obliczenia arytmetyczne.

**Kryteria akceptacji:**
- [x] 1. Wynik dodawania `2 + 3` wynosi `5`.
- [x] 2. Wynik dodawania `-5 + 3` wynosi `-2`.
- [x] 3. Wynik dodawania `0 + 0` wynosi `0`.

### [x] US-02: Odejmowanie liczb całkowitych
Jako programista chcę odejmować liczby całkowite, aby obliczać różnice między wartościami.

**Kryteria akceptacji:**
- [x] 1. Wynik odejmowania `10 - 4` wynosi `6`.
- [x] 2. Wynik odejmowania `3 - 8` wynosi `-5`.
- [x] 3. Wynik odejmowania `-4 - (-6)` wynosi `2`.

### [x] US-03: Mnożenie liczb całkowitych
Jako programista chcę mnożyć liczby całkowite, aby obliczać iloczyny i wielokrotności.

**Kryteria akceptacji:**
- [x] 1. Wynik mnożenia `6 * 7` wynosi `42`.
- [x] 2. Wynik mnożenia `-4 * 3` wynosi `-12`.
- [x] 3. Wynik mnożenia `123 * 0` wynosi `0`.

### [x] US-04: Dzielenie całkowite
Jako programista chcę dzielić liczby całkowite z obcięciem części ułamkowej w stronę zera, aby otrzymywać wyniki zgodne z arytmetyką całkowitoliczbową kalkulatora Windows.

**Kryteria akceptacji:**
- [x] 1. Wynik dzielenia `8 / 2` wynosi `4`.
- [x] 2. Wynik dzielenia `7 / 2` wynosi `3`.
- [x] 3. Wynik dzielenia `-7 / 2` wynosi `-3`.

### [x] US-05: Obsługa błędu dzielenia przez zero
Jako programista chcę otrzymywać czytelny komunikat błędu przy próbie dzielenia przez zero, aby uniknąć awarii aplikacji i natychmiast wykryć niepoprawne działanie.

**Kryteria akceptacji:**
- [x] 1. Próba obliczenia `5 / 0` zgłasza błąd dzielenia przez zero (komunikat „Nie można dzielić przez zero”).
- [x] 2. Próba obliczenia `0 / 0` zgłasza błąd nieokreślonego wyniku (komunikat „Wynik jest niezdefiniowany”).
- [x] 3. Po wyczyszczeniu błędu kalkulator wraca do poprawnego stanu początkowego i pozwala wykonać kolejne obliczenie (np. `2 + 2 = 4`).

### [ ] US-06: Zmiana znaku liczby (+/-)
Jako programista chcę zmieniać znak aktualnie wprowadzonej liczby, aby swobodnie wykonywać operacje na liczbach ujemnych.

**Kryteria akceptacji:**
- [ ] 1. Zmiana znaku liczby `15` daje `-15`.
- [ ] 2. Zmiana znaku liczby `-15` daje `15`.
- [ ] 3. Zmiana znaku liczby `0` pozostawia wartość `0`.

### [x] US-07: Przełączanie między systemami liczbowymi (HEX, DEC, OCT, BIN)
Jako programista chcę przełączać się między systemami liczbowymi HEX, DEC, OCT i BIN, aby wprowadzać dane i odczytywać wyniki w formacie używanym w programowaniu niskopoziomowym.

**Kryteria akceptacji:**
- [x] 1. Wartość `255` (DEC) przy rozmiarze słowa co najmniej WORD po przełączeniu systemu jest reprezentowana jako `FF` (HEX), `377` (OCT) oraz `11111111` (BIN).
- [x] 2. Wartość `1A` (HEX) po przełączeniu na DEC wynosi `26`, na OCT `32`, a na BIN `11010`.
- [x] 3. Wartość `0` w każdym z czterech systemów liczbowych jest reprezentowana jako `0`.

### [x] US-08: Walidacja cyfr dla aktywnego systemu liczbowego
Jako programista chcę mieć zablokowane wprowadzanie cyfr spoza aktywnego systemu liczbowego, aby uniknąć pomyłek podczas wpisywania danych.

**Kryteria akceptacji:**
- [x] 1. W systemie BIN akceptowane są wyłącznie znaki `0` i `1`, a próba wprowadzenia `2` lub `A` jest odrzucana.
- [x] 2. W systemie OCT akceptowane są wyłącznie znaki `0`–`7`, a próba wprowadzenia `8` lub `9` jest odrzucana.
- [x] 3. W systemie HEX akceptowane są znaki `0`–`9` oraz `A`–`F` (niezależnie od wielkości liter), a próba wprowadzenia znaku `G` jest odrzucana.

### [x] US-09: Zachowanie wyniku i reprezentacja liczb ujemnych (U2) przy zmianie systemu
Jako programista chcę otrzymywać automatycznie przeliczony wynik po zmianie systemu liczbowego z uwzględnieniem kodu uzupełnieniowego do dwóch (U2), aby poprawnie odczytywać reprezentację bitową liczb ujemnych.

**Kryteria akceptacji:**
- [x] 1. Po obliczeniu `10 + 5` w DEC (`15`) i przełączeniu systemu wyświetlany wynik wynosi `F` (HEX), `17` (OCT) oraz `1111` (BIN).
- [x] 2. Wartość `-1` (DEC) przy rozmiarze słowa BYTE po przełączeniu na HEX wynosi `FF`, na OCT `377`, a na BIN `11111111`.
- [x] 3. Wartość `-1` (DEC) przy rozmiarze słowa DWORD po przełączeniu na HEX wynosi `FFFFFFFF`.

## Should-have

### [ ] US-10: Operacja bitowa AND
Jako programista chcę wykonywać bitową koniunkcję (AND) dwóch liczb całkowitych, aby nakładać maski bitowe i sprawdzać ustawione flagi.

**Kryteria akceptacji:**
- [ ] 1. Wynik `12 AND 10` (`1100 AND 1010`) wynosi `8` (`1000`).
- [ ] 2. Wynik `0xFF AND 0x0F` wynosi `0x0F` (`15`).
- [ ] 3. Wynik `42 AND 0` wynosi `0`.

### [ ] US-11: Operacja bitowa OR
Jako programista chcę wykonywać bitową alternatywę (OR) dwóch liczb całkowitych, aby łączyć flagi i ustawiać wybrane bity.

**Kryteria akceptacji:**
- [ ] 1. Wynik `12 OR 10` (`1100 OR 1010`) wynosi `14` (`1110`).
- [ ] 2. Wynik `0xF0 OR 0x0F` (w trybie DWORD/QWORD) wynosi `0xFF` (`255`).
- [ ] 3. Wynik `42 OR 0` wynosi `42`.

### [ ] US-12: Operacja bitowa XOR
Jako programista chcę wykonywać bitową alternatywę wykluczającą (XOR) dwóch liczb całkowitych, aby przełączać wybrane bity i obliczać proste sumy kontrolne.

**Kryteria akceptacji:**
- [ ] 1. Wynik `12 XOR 10` (`1100 XOR 1010`) wynosi `6` (`0110`).
- [ ] 2. Wynik `15 XOR 15` wynosi `0`.
- [ ] 3. Wynik `0x0F XOR 0xFF` (w trybie DWORD/QWORD) wynosi `0xF0` (`240`).

### [ ] US-13: Operacja bitowa NOT
Jako programista chcę wykonywać negację bitową (NOT) liczby w ramach bieżącego rozmiaru słowa, aby odwracać wszystkie bity wartości.

**Kryteria akceptacji:**
- [ ] 1. W trybie BYTE wynik `NOT 0` wynosi `-1` (`FF` w HEX, `11111111` w BIN).
- [ ] 2. W trybie BYTE wynik `NOT 5` wynosi `-6` (`FA` w HEX, `11111010` w BIN).
- [ ] 3. Wynik `NOT (-1)` wynosi `0` niezależnie od wybranego rozmiaru słowa.

### [ ] US-14: Przesunięcie bitowe w lewo (Lsh)
Jako programista chcę przesuwać bity liczby w lewo o zadaną liczbę pozycji (Lsh), aby szybko mnożyć przez potęgi dwójki i budować maski bitowe.

**Kryteria akceptacji:**
- [ ] 1. Wynik `1 Lsh 3` wynosi `8`.
- [ ] 2. Wynik `5 Lsh 1` wynosi `10`.
- [ ] 3. W trybie BYTE wynik `64 Lsh 1` (`01000000 << 1`) wynosi `-128` (`10000000`), a wynik `1 Lsh 8` po obcięciu do 8 bitów wynosi `0`.

### [ ] US-15: Przesunięcie bitowe w prawo (Rsh)
Jako programista chcę przesuwać bity liczby w prawo o zadaną liczbę pozycji (Rsh), aby wykonywać przesunięcie arytmetyczne i wyodrębniać starsze bity.

**Kryteria akceptacji:**
- [ ] 1. Wynik `8 Rsh 2` wynosi `2`.
- [ ] 2. Wynik `5 Rsh 1` wynosi `2`.
- [ ] 3. W przesunięciu arytmetycznym wynik `-8 Rsh 1` zachowuje bit znaku i wynosi `-4`.

### [x] US-16: Przełączanie rozmiaru słowa (QWORD, DWORD, WORD, BYTE)
Jako programista chcę przełączać rozmiar słowa między QWORD (64-bit), DWORD (32-bit), WORD (16-bit) i BYTE (8-bit), aby symulować typy całkowitoliczbowe o ustalonej szerokości.

**Kryteria akceptacji:**
- [x] 1. Domyślnym rozmiarem słowa po uruchomieniu kalkulatora jest QWORD (64 bity).
- [x] 2. Zakres wartości ze znakiem (U2) odpowiada wybranej szerokości: BYTE (`-128`..`127`), WORD (`-32768`..`32767`), DWORD (`-2147483648`..`2147483647`), QWORD (`-9223372036854775808`..`9223372036854775807`).
- [x] 3. Przełączenie rozmiaru słowa w górę zachowuje wartość ze znakiem (rozszerzenie znaku), np. `-1` w BYTE (`FF`) po przełączeniu na WORD to nadal `-1` (`FFFF`).

### [x] US-17: Obcinanie starszych bitów przy zmianie rozmiaru słowa w dół i przepełnieniu
Jako programista chcę widzieć obcięcie starszych bitów zgodne z kodem U2 przy zmniejszaniu rozmiaru słowa i przepełnieniu, aby obserwować rzeczywiste zachowanie rejestrów procesora.

**Kryteria akceptacji:**
- [x] 1. Wartość `256` (`0x100`) w trybie DWORD po przełączeniu na BYTE zostaje obcięta do `0` (`0x00`).
- [x] 2. Wartość `255` (`0xFF`) w trybie DWORD po przełączeniu na BYTE jest interpretowana jako `-1` (`0xFF`), a `128` (`0x80`) jako `-128` (`0x80`).
- [x] 3. W trybie BYTE wynik działania `127 + 1` zawija się w U2 do `-128` bez zgłaszania błędu.

### [ ] US-18: Reszta z dzielenia całkowitego (MOD)
Jako programista chcę obliczać resztę z dzielenia całkowitego (MOD), aby sprawdzać podzielność oraz wyrównanie adresów w pamięci.

**Kryteria akceptacji:**
- [ ] 1. Wynik `10 MOD 3` wynosi `1`.
- [ ] 2. Wynik `16 MOD 4` wynosi `0`.
- [ ] 3. Próba obliczenia `10 MOD 0` zgłasza błąd dzielenia przez zero / nieokreślonego wyniku.

## Could-have

### [ ] US-19: Historia obliczeń
Jako programista chcę przeglądać historię wykonanych obliczeń, aby wracać do wcześniejszych wyników bez ich ponownego wpisywania.

**Kryteria akceptacji:**
- [ ] 1. Każde zakończone obliczenie (np. `5 + 3 = 8`) jest dopisywane do historii w porządku chronologicznym.
- [ ] 2. Użytkownik może odczytać listę dotychczas zapisanych operacji wraz z ich wynikami.
- [ ] 3. Wyczyszczenie historii usuwa wszystkie wpisy, pozostawiając pustą listę.

### [ ] US-20: Kopiowanie wyniku w aktywnym systemie liczbowym
Jako programista chcę kopiować bieżący wynik w aktywnym systemie liczbowym, aby wklejać wartości HEX, DEC, OCT lub BIN bezpośrednio do kodu lub debuggera.

**Kryteria akceptacji:**
- [ ] 1. Skopiowanie wartości `255` w trybie HEX (dla rozmiaru słowa co najmniej WORD) zwraca ciąg `FF`.
- [ ] 2. Skopiowanie wartości `10` w trybie BIN zwraca ciąg `1010`.
- [ ] 3. Operacja kopiowania nie modyfikuje bieżącego wyniku ani stanu kalkulatora.

### [ ] US-21: Przełączanie pojedynczych bitów (Bit Toggle)
Jako programista chcę bezpośrednio przełączać pojedyncze bity bieżącej liczby, aby szybko eksperymentować z flagami i maskami bitowymi.

**Kryteria akceptacji:**
- [ ] 1. Ustawienie bitu o indeksie `0` dla wartości `0` zmienia wynik na `1`, a następnie ustawienie bitu o indeksie `3` zmienia wynik na `9` (`1001`).
- [ ] 2. Wyzerowanie bitu o indeksie `0` dla wartości `9` zmienia wynik na `8` (`1000`).
- [ ] 3. Indeks przełączanego bitu jest ograniczony do aktywnego rozmiaru słowa (np. `0`–`7` w trybie BYTE; ustawienie bitu `7` dla wartości `0` daje `-128` w U2).
