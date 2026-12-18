# Wizualizator algorytmów sortowania

Projekt z przedmiotu **Algorytmy i struktury danych**: wizualizacja i analiza porównawcza sześciu algorytmów sortowania w Pythonie.

![Wizualizator w trakcie sortowania szybkiego](zrzuty/02_quick_w_trakcie.png)

📄 **Sprawozdanie:** [Sprawozdanie.pdf](Sprawozdanie.pdf)

## Algorytmy

| Algorytm | Najlepszy | Średni | Najgorszy | Pamięć | Stabilny |
|---|---|---|---|---|---|
| Bąbelkowe (Bubble) | O(n) | O(n²) | O(n²) | O(1) | tak |
| Przez wybór (Selection) | O(n²) | O(n²) | O(n²) | O(1) | nie |
| Przez wstawianie (Insertion) | O(n) | O(n²) | O(n²) | O(1) | tak |
| Przez scalanie (Merge) | O(n log n) | O(n log n) | O(n log n) | O(n) | tak |
| Szybkie (Quick) | O(n log n) | O(n log n) | O(n²) | O(log n) | nie |
| Przez kopcowanie (Heap) | O(n log n) | O(n log n) | O(n log n) | O(1) | nie |

## Funkcje

- animacja sortowania krok po kroku: żółty kolor oznacza porównanie, czerwony zapis lub zamianę, zielony stan posortowany,
- wybór algorytmu, rodzaju danych (losowe, posortowane, odwrócone, prawie posortowane), rozmiaru i szybkości,
- praca krokowa, licznik porównań i zapisów,
- tabela porównawcza wszystkich algorytmów dla bieżących danych,
- pomiary wydajności z wykresami.

## Uruchomienie

Wymagany Python 3.10+ (biblioteka `tkinter` jest w standardowej instalacji).

```bash
pip install -r requirements.txt        # tylko do wykresów i PDF
python visualizer.py                   # wizualizator
python -m unittest -v test_sorting.py  # testy
python benchmark.py                    # pomiary -> folder wyniki/
python build_pdf.py                    # sprawozdanie -> Sprawozdanie.pdf
```

## Struktura

| Plik | Zawartość |
|---|---|
| `sorting_algorithms.py` | algorytmy (jako generatory kroków), generator danych, zliczanie operacji |
| `visualizer.py` | interfejs graficzny (tkinter) |
| `test_sorting.py` | testy poprawności, stabilności i liczby operacji |
| `benchmark.py` | pomiary wydajności, CSV, tabele, wykresy |
| `build_pdf.py` | generowanie sprawozdania PDF |
| `wyniki/` | wyniki pomiarów i wykresy |
| `zrzuty/` | zrzuty ekranu programu |

## Wybrane wyniki

![Wpływ rodzaju danych na czas](wyniki/rodzaje_danych.png)

- Dla n = 2000 i danych losowych quick sort jest około 68 razy szybszy od sortowania bąbelkowego.
- Na danych prawie posortowanych insertion sort działa w czasie liniowym i wygrywa ze wszystkimi algorytmami O(n log n).
