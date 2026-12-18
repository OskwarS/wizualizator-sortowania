
### Dane: losowe

| Algorytm | n=100 | n=250 | n=500 | n=1000 | n=2000 |
|---|---:|---:|---:|---:|---:|
| Bąbelkowe (Bubble) | 0.75 ms | 4.87 ms | 20.54 ms | 84.85 ms | 351.08 ms |
| Przez wybór (Selection) | 0.43 ms | 2.62 ms | 11.47 ms | 44.86 ms | 175.01 ms |
| Przez wstawianie (Insertion) | 0.56 ms | 3.51 ms | 14.57 ms | 60.51 ms | 248.24 ms |
| Przez scalanie (Merge) | 0.23 ms | 0.67 ms | 1.62 ms | 3.55 ms | 8.09 ms |
| Szybkie (Quick) | 0.13 ms | 0.42 ms | 1.07 ms | 2.31 ms | 5.17 ms |
| Przez kopcowanie (Heap) | 0.20 ms | 0.61 ms | 1.43 ms | 3.22 ms | 7.31 ms |
| sorted() – Timsort | 0.00 ms | 0.01 ms | 0.03 ms | 0.06 ms | 0.13 ms |

Liczba porównań (dane: losowe):

| Algorytm | n=100 | n=250 | n=500 | n=1000 | n=2000 |
|---|---:|---:|---:|---:|---:|
| Bąbelkowe (Bubble) | 4929 | 30972 | 124254 | 498015 | 1994814 |
| Przez wybór (Selection) | 4950 | 31125 | 124750 | 499500 | 1999000 |
| Przez wstawianie (Insertion) | 2388 | 15701 | 61070 | 242742 | 973847 |
| Przez scalanie (Merge) | 541 | 1677 | 3839 | 8694 | 19430 |
| Szybkie (Quick) | 611 | 2284 | 5074 | 10668 | 23935 |
| Przez kopcowanie (Heap) | 1033 | 3212 | 7408 | 16903 | 37688 |

### Dane: posortowane

| Algorytm | n=100 | n=250 | n=500 | n=1000 | n=2000 |
|---|---:|---:|---:|---:|---:|
| Bąbelkowe (Bubble) | 0.01 ms | 0.02 ms | 0.05 ms | 0.10 ms | 0.22 ms |
| Przez wybór (Selection) | 0.43 ms | 2.60 ms | 10.93 ms | 43.82 ms | 174.11 ms |
| Przez wstawianie (Insertion) | 0.01 ms | 0.03 ms | 0.06 ms | 0.12 ms | 0.25 ms |
| Przez scalanie (Merge) | 0.19 ms | 0.57 ms | 1.31 ms | 2.93 ms | 6.39 ms |
| Szybkie (Quick) | 0.09 ms | 0.25 ms | 0.61 ms | 1.35 ms | 3.03 ms |
| Przez kopcowanie (Heap) | 0.21 ms | 0.64 ms | 1.53 ms | 3.31 ms | 7.41 ms |
| sorted() – Timsort | 0.00 ms | 0.00 ms | 0.00 ms | 0.01 ms | 0.01 ms |

Liczba porównań (dane: posortowane):

| Algorytm | n=100 | n=250 | n=500 | n=1000 | n=2000 |
|---|---:|---:|---:|---:|---:|
| Bąbelkowe (Bubble) | 99 | 249 | 499 | 999 | 1999 |
| Przez wybór (Selection) | 4950 | 31125 | 124750 | 499500 | 1999000 |
| Przez wstawianie (Insertion) | 99 | 249 | 499 | 999 | 1999 |
| Przez scalanie (Merge) | 316 | 983 | 2216 | 4932 | 10864 |
| Szybkie (Quick) | 480 | 1503 | 3498 | 7987 | 17964 |
| Przez kopcowanie (Heap) | 1081 | 3363 | 7756 | 17583 | 39159 |

### Dane: odwrócone

| Algorytm | n=100 | n=250 | n=500 | n=1000 | n=2000 |
|---|---:|---:|---:|---:|---:|
| Bąbelkowe (Bubble) | 1.04 ms | 6.52 ms | 27.07 ms | 112.75 ms | 463.60 ms |
| Przez wybór (Selection) | 0.42 ms | 2.63 ms | 11.09 ms | 44.79 ms | 179.87 ms |
| Przez wstawianie (Insertion) | 1.09 ms | 6.83 ms | 28.46 ms | 121.23 ms | 483.85 ms |
| Przez scalanie (Merge) | 0.19 ms | 0.56 ms | 1.32 ms | 3.01 ms | 6.53 ms |
| Szybkie (Quick) | 0.12 ms | 0.35 ms | 0.84 ms | 1.96 ms | 4.27 ms |
| Przez kopcowanie (Heap) | 0.18 ms | 0.55 ms | 1.29 ms | 2.98 ms | 6.68 ms |
| sorted() – Timsort | 0.00 ms | 0.00 ms | 0.00 ms | 0.01 ms | 0.01 ms |

Liczba porównań (dane: odwrócone):

| Algorytm | n=100 | n=250 | n=500 | n=1000 | n=2000 |
|---|---:|---:|---:|---:|---:|
| Bąbelkowe (Bubble) | 4950 | 31125 | 124750 | 499500 | 1999000 |
| Przez wybór (Selection) | 4950 | 31125 | 124750 | 499500 | 1999000 |
| Przez wstawianie (Insertion) | 4950 | 31125 | 124750 | 499500 | 1999000 |
| Przez scalanie (Merge) | 356 | 1011 | 2272 | 5044 | 11088 |
| Szybkie (Quick) | 514 | 1588 | 3696 | 8406 | 18799 |
| Przez kopcowanie (Heap) | 944 | 3007 | 7010 | 15965 | 35964 |

### Dane: prawie posortowane

| Algorytm | n=100 | n=250 | n=500 | n=1000 | n=2000 |
|---|---:|---:|---:|---:|---:|
| Bąbelkowe (Bubble) | 0.02 ms | 0.05 ms | 0.16 ms | 0.34 ms | 0.68 ms |
| Przez wybór (Selection) | 0.43 ms | 2.65 ms | 10.94 ms | 43.94 ms | 174.31 ms |
| Przez wstawianie (Insertion) | 0.01 ms | 0.03 ms | 0.07 ms | 0.14 ms | 0.28 ms |
| Przez scalanie (Merge) | 0.19 ms | 0.57 ms | 1.29 ms | 2.91 ms | 6.52 ms |
| Szybkie (Quick) | 0.09 ms | 0.26 ms | 0.63 ms | 1.42 ms | 3.20 ms |
| Przez kopcowanie (Heap) | 0.21 ms | 0.63 ms | 1.49 ms | 3.31 ms | 7.55 ms |
| sorted() – Timsort | 0.00 ms | 0.00 ms | 0.01 ms | 0.01 ms | 0.02 ms |

Liczba porównań (dane: prawie posortowane):

| Algorytm | n=100 | n=250 | n=500 | n=1000 | n=2000 |
|---|---:|---:|---:|---:|---:|
| Bąbelkowe (Bubble) | 197 | 497 | 997 | 2994 | 5994 |
| Przez wybór (Selection) | 4950 | 31125 | 124750 | 499500 | 1999000 |
| Przez wstawianie (Insertion) | 104 | 261 | 522 | 1047 | 2091 |
| Przez scalanie (Merge) | 317 | 989 | 2232 | 4955 | 10907 |
| Szybkie (Quick) | 483 | 1514 | 3519 | 8034 | 18070 |
| Przez kopcowanie (Heap) | 1085 | 3359 | 7756 | 17558 | 39180 |
