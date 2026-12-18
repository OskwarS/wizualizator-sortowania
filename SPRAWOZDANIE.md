# Wizualizator i analiza porównawcza algorytmów sortowania

*Szkic sprawozdania. Uzupełnij dane autora, a w rozdziale 5 wstaw zrzut ekranu programu i wykresy z folderu `wyniki/`.*

---

## 1. Cel projektu

Celem projektu było opracowanie programu, który:
1. implementuje sześć klasycznych algorytmów sortowania,
2. **wizualizuje** ich działanie krok po kroku w interfejsie graficznym,
3. pozwala **zmierzyć i porównać** ich wydajność (czas, liczbę porównań, liczbę zapisów) dla danych różnego rozmiaru i rodzaju.

Na podstawie pomiarów oceniono, który algorytm sprawdza się najlepiej w danej sytuacji, i porównano wyniki z teoretyczną złożonością obliczeniową.

## 2. Opis problemu

Sortowanie polega na ułożeniu elementów ciągu w porządku niemalejącym. To jeden z najczęściej wykonywanych kroków w informatyce (wyszukiwanie binarne, bazy danych, usuwanie duplikatów, algorytmy grafowe). Nie istnieje jeden algorytm najlepszy we wszystkich sytuacjach. Wybór zależy od:
- rozmiaru danych `n`,
- ich początkowego uporządkowania,
- dostępnej pamięci,
- wymogu **stabilności** (czy elementy równe zachowują kolejność).

## 3. Wybrane algorytmy i uzasadnienie doboru

| Algorytm | Najlepszy | Średni | Najgorszy | Pamięć | Stabilny |
|---|---|---|---|---|---|
| Bąbelkowe (Bubble) | O(n) | O(n²) | O(n²) | O(1) | tak |
| Przez wybór (Selection) | O(n²) | O(n²) | O(n²) | O(1) | nie |
| Przez wstawianie (Insertion) | O(n) | O(n²) | O(n²) | O(1) | tak |
| Przez scalanie (Merge) | O(n log n) | O(n log n) | O(n log n) | O(n) | tak |
| Szybkie (Quick) | O(n log n) | O(n log n) | O(n²) | O(log n) | nie |
| Przez kopcowanie (Heap) | O(n log n) | O(n log n) | O(n log n) | O(1) | nie |

**Dlaczego te algorytmy:**
- **Trzy algorytmy O(n²)** to proste metody porównawcze. Każda działa inaczej: bąbelkowe zamienia sąsiadów, przez wybór szuka minimum, przez wstawianie wstawia element w posortowaną część. Pozwalają pokazać, że algorytmy z tą samą złożonością mogą zachowywać się bardzo różnie zależnie od danych.
- **Trzy algorytmy O(n log n)** reprezentują trzy różne podejścia i struktury danych:
  - *merge sort*: metoda „dziel i zwyciężaj” z tablicą pomocniczą, gwarantowane O(n log n) i stabilność,
  - *quick sort*: „dziel i zwyciężaj” z podziałem względem pivota, w praktyce zwykle najszybszy,
  - *heap sort*: wykorzystuje strukturę **kopca binarnego**, gwarantuje O(n log n) bez dodatkowej pamięci.
- **Punktem odniesienia** jest wbudowane `sorted()` Pythona (Timsort, hybryda merge i insertion sort zaimplementowana w C).

### Decyzje implementacyjne
- **Algorytmy jako generatory.** Każdy algorytm po każdej operacji zwraca (`yield`) krok: `("cmp", i, j)`, `("swap", i, j)` albo `("set", i, v)`. Ten sam kod służy do animacji w UI i do zliczania operacji w pomiarach, więc wizualizacja pokazuje dokładnie ten algorytm, który jest mierzony.
- **Bubble sort z wczesnym zakończeniem:** jeśli w przejściu nie było zamiany, tablica jest posortowana, co daje O(n) dla danych posortowanych.
- **Quick sort:** pivot to środkowy element, co chroni przed przypadkiem O(n²) dla danych posortowanych i odwróconych, w który wpada wersja z pivotem na końcu. Rekurencja schodzi tylko do mniejszej części, więc głębokość stosu wynosi O(log n).
- **Merge sort:** warunek `<=` przy scalaniu zapewnia stabilność.

## 4. Implementacja

| Plik | Zawartość |
|---|---|
| `sorting_algorithms.py` | algorytmy, generator danych testowych, funkcja `run_counted` zliczająca operacje |
| `visualizer.py` | interfejs graficzny (tkinter) |
| `test_sorting.py` | testy poprawności (unittest) |
| `benchmark.py` | pomiary, zapis CSV, tabele i wykresy (matplotlib) |

### Interfejs użytkownika
- wybór algorytmu, rodzaju danych (losowe, posortowane, odwrócone, prawie posortowane), rozmiaru (5–300) i szybkości animacji,
- przyciski: *Nowe dane*, *Start/Pauza*, *Krok* (praca krokowa), *Reset*,
- kolory słupków: żółty oznacza porównanie, czerwony zapis lub zamianę, zielony stan posortowany,
- licznik porównań, zapisów i kroków oraz złożoność wybranego algorytmu,
- *Porównaj wszystkie*: tabela wyników wszystkich algorytmów dla bieżących danych.

### Jak uruchomić
```
pip install matplotlib          # potrzebne tylko do wykresów
python visualizer.py            # wizualizator
python -m unittest -v test_sorting.py   # testy
python benchmark.py             # pomiary -> folder wyniki/
```

## 5. Testy

### 5.1 Testy poprawności (`test_sorting.py`), wynik: 12/12 OK
- przypadki brzegowe: pusta lista, 1 element, 2 elementy, duplikaty, same jednakowe wartości, liczby ujemne, liczby zmiennoprzecinkowe, dane posortowane i odwrócone,
- 50 losowych list (do 200 elementów) dla każdego algorytmu, porównanych z wynikiem `sorted()`,
- wszystkie rodzaje danych dla n = 300,
- dane wejściowe nie są modyfikowane,
- **stabilność**: dla algorytmów oznaczonych jako stabilne sprawdzono zachowanie kolejności równych kluczy,
- **liczba operacji** w przypadkach policzalnych ręcznie, np. bubble sort na danych posortowanych wykonuje dokładnie n−1 porównań, a selection sort zawsze n(n−1)/2.

### 5.2 Testy wydajności (`benchmark.py`)
- rozmiary: n = 100, 250, 500, 1000, 2000,
- 4 rodzaje danych, każdy pomiar powtórzony 3 razy (mediana czasu),
- mierzone: czas, liczba porównań, liczba zapisów (zamiana = 2 zapisy).

*Wstaw tutaj: zrzut ekranu programu oraz wykresy `wyniki/czas_losowe.png`, `wyniki/porownania_losowe.png`, `wyniki/rodzaje_danych.png`.*

## 6. Wyniki

### Czas [ms], dane losowe

| Algorytm | n=100 | n=500 | n=1000 | n=2000 |
|---|---:|---:|---:|---:|
| Bąbelkowe | 0.75 | 20.54 | 84.85 | 351.08 |
| Przez wybór | 0.43 | 11.47 | 44.86 | 175.01 |
| Przez wstawianie | 0.56 | 14.57 | 60.51 | 248.24 |
| Przez scalanie | 0.23 | 1.62 | 3.55 | 8.09 |
| Szybkie | 0.13 | 1.07 | 2.31 | **5.17** |
| Przez kopcowanie | 0.20 | 1.43 | 3.22 | 7.31 |
| `sorted()` (Timsort, C) | 0.00 | 0.03 | 0.06 | 0.13 |

### Czas [ms] dla n = 1000 w zależności od rodzaju danych

| Algorytm | losowe | posortowane | odwrócone | prawie posort. |
|---|---:|---:|---:|---:|
| Bąbelkowe | 84.85 | **0.10** | 112.75 | 0.34 |
| Przez wybór | 44.86 | 43.82 | 44.79 | 43.94 |
| Przez wstawianie | 60.51 | **0.12** | 121.23 | **0.14** |
| Przez scalanie | 3.55 | 2.93 | 3.01 | 2.91 |
| Szybkie | 2.31 | 1.35 | 1.96 | 1.42 |
| Przez kopcowanie | 3.22 | 3.31 | 2.98 | 3.31 |

Pełne tabele są w pliku `wyniki/tabele.md`, a surowe dane w `wyniki/wyniki.csv`. *Czasy zależą od komputera, więc po ponownym uruchomieniu pomiarów podmień liczby.*

## 7. Analiza i ocena wyników

1. **Zgodność z teorią.** Dwukrotny wzrost n (1000 → 2000) zwiększa czas algorytmów O(n²) około 4 razy (np. bubble: 84.85 → 351.08 ms, ×4.1). Dla algorytmów O(n log n) wzrost wynosi około 2.2 razy (np. quick: 2.31 → 5.17 ms), co odpowiada wzorowi 2·log(2000)/log(1000) ≈ 2.2. Liczba porównań selection sort wynosi dokładnie n(n−1)/2 = 1 999 000 dla n = 2000.
2. **Algorytmy O(n log n) wygrywają dla dużych danych.** Dla n = 2000 i danych losowych quick sort jest około 68 razy szybszy od bubble sort. Różnica rośnie wraz z n.
3. **Najszybszy w praktyce był quick sort**, mimo że wykonuje więcej porównań niż merge sort (23 935 wobec 19 430). Działa w miejscu i nie kopiuje podtablic, więc ma mniejszy narzut.
4. **Heap sort** wykonuje najwięcej porównań spośród szybkich algorytmów (około 2·n·log n), ale gwarantuje O(n log n) bez dodatkowej pamięci.
5. **Rodzaj danych ma ogromne znaczenie:**
   - insertion i bubble sort na danych posortowanych i prawie posortowanych działają w czasie liniowym i są wtedy **szybsze od wszystkich algorytmów O(n log n)**,
   - dla danych odwróconych to ich najgorszy przypadek (wolniejszy niż dla losowych),
   - selection sort zawsze wykonuje tyle samo porównań, bo nie korzysta z uporządkowania danych,
   - merge i heap sort są przewidywalne, ich czas prawie nie zależy od danych.
6. **Insertion sort jest najlepszym z prostych algorytmów:** wykonuje średnio około 2 razy mniej porównań niż bubble sort (973 847 wobec 1 994 814 dla n = 2000). Dlatego wykorzystuje się go w algorytmach hybrydowych (Timsort, introsort) do sortowania małych fragmentów.
7. **`sorted()` jest kilkadziesiąt razy szybsze** od najlepszej implementacji w czystym Pythonie. Wynika to z implementacji w C (brak narzutu interpretera i generatorów) i z wykorzystania naturalnie posortowanych fragmentów danych przez Timsort.

### Ograniczenia pomiarów
- Implementacje oparte na generatorach mają stały narzut na każdą operację. Bezwzględne czasy są więc zawyżone, ale proporcje i trendy między algorytmami pozostają wiarygodne. Dlatego mierzono też liczbę operacji, która nie zależy od sprzętu.
- Pomiary wykonano dla n ≤ 2000, bo dla większych n algorytmy O(n²) działają bardzo długo.

## 8. Wnioski – kiedy który algorytm?

| Sytuacja | Zalecany algorytm |
|---|---|
| Duże, losowe dane | quick sort (najszybszy w praktyce) |
| Potrzebna gwarancja czasu i stabilność | merge sort |
| Gwarancja czasu i mało pamięci | heap sort |
| Dane prawie posortowane, małe n | insertion sort |
| Nauka, wizualizacja | bubble sort i selection sort (w praktyce się ich nie stosuje) |
| Program produkcyjny w Pythonie | wbudowane `sorted()` / `list.sort()` |

Projekt potwierdził, że złożoność teoretyczna dobrze przewiduje zachowanie algorytmów dla dużych n. Przy wyborze metody trzeba jednak uwzględnić charakter danych, wymagania pamięciowe i stabilność. Wizualizacja pomaga zrozumieć, *dlaczego* tak jest: na przykład widać, że insertion sort na prawie posortowanych danych wykonuje tylko kilka ruchów.
