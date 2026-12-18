"""
Algorytmy sortowania zapisane jako GENERATORY kroków.

Każdy algorytm sortuje listę "w miejscu" i po każdej ważnej operacji
zwraca (yield) krok opisujący, co się stało:

    ("cmp",  i, j)      - porównanie elementów a[i] i a[j]
    ("swap", i, j)      - zamiana elementów a[i] i a[j]
    ("set",  i, value)  - zapis wartości value pod indeks i (merge sort)

Dzięki temu ten sam kod służy:
  * wizualizatorowi (rysuje słupki krok po kroku),
  * testom i pomiarom (zliczają porównania i zapisy).
"""

import random
import time

# ---------------------------------------------------------------------------
# Algorytmy O(n^2)
# ---------------------------------------------------------------------------


def bubble_sort(a):
    """Sortowanie bąbelkowe z wczesnym zakończeniem (gdy brak zamian)."""
    n = len(a)
    for end in range(n - 1, 0, -1):
        swapped = False
        for i in range(end):
            yield ("cmp", i, i + 1)
            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]
                yield ("swap", i, i + 1)
                swapped = True
        if not swapped:  # tablica już posortowana -> koniec
            return


def selection_sort(a):
    """Sortowanie przez wybór: szukamy minimum i stawiamy je na początek."""
    n = len(a)
    for i in range(n - 1):
        m = i
        for j in range(i + 1, n):
            yield ("cmp", m, j)
            if a[j] < a[m]:
                m = j
        if m != i:
            a[i], a[m] = a[m], a[i]
            yield ("swap", i, m)


def insertion_sort(a):
    """Sortowanie przez wstawianie: element "przesuwa się" w lewo na swoje miejsce."""
    for i in range(1, len(a)):
        j = i
        while j > 0:
            yield ("cmp", j - 1, j)
            if a[j - 1] > a[j]:
                a[j - 1], a[j] = a[j], a[j - 1]
                yield ("swap", j - 1, j)
                j -= 1
            else:
                break


# ---------------------------------------------------------------------------
# Algorytmy O(n log n)
# ---------------------------------------------------------------------------


def merge_sort(a):
    """Sortowanie przez scalanie (dziel i zwyciężaj), pamięć pomocnicza O(n)."""
    yield from _merge_sort(a, 0, len(a))


def _merge_sort(a, lo, hi):
    if hi - lo <= 1:
        return
    mid = (lo + hi) // 2
    yield from _merge_sort(a, lo, mid)
    yield from _merge_sort(a, mid, hi)

    left = a[lo:mid]
    right = a[mid:hi]
    i = j = 0
    k = lo
    while i < len(left) and j < len(right):
        yield ("cmp", k, mid + j)
        if left[i] <= right[j]:  # <= zapewnia stabilność
            a[k] = left[i]
            i += 1
        else:
            a[k] = right[j]
            j += 1
        yield ("set", k, a[k])
        k += 1
    while i < len(left):
        a[k] = left[i]
        yield ("set", k, a[k])
        i += 1
        k += 1
    while j < len(right):
        a[k] = right[j]
        yield ("set", k, a[k])
        j += 1
        k += 1


def quick_sort(a):
    """Sortowanie szybkie (podział Lomuto, pivot = środkowy element)."""
    yield from _quick_sort(a, 0, len(a) - 1)


def _quick_sort(a, lo, hi):
    # Rekurencja tylko na mniejszej części -> głębokość stosu O(log n).
    while lo < hi:
        p = yield from _partition(a, lo, hi)
        if p - lo < hi - p:
            yield from _quick_sort(a, lo, p - 1)
            lo = p + 1
        else:
            yield from _quick_sort(a, p + 1, hi)
            hi = p - 1


def _partition(a, lo, hi):
    mid = (lo + hi) // 2
    if mid != hi:  # pivot ze środka przenosimy na koniec
        a[mid], a[hi] = a[hi], a[mid]
        yield ("swap", mid, hi)
    pivot = a[hi]
    i = lo
    for j in range(lo, hi):
        yield ("cmp", j, hi)
        if a[j] < pivot:
            if i != j:
                a[i], a[j] = a[j], a[i]
                yield ("swap", i, j)
            i += 1
    if i != hi:
        a[i], a[hi] = a[hi], a[i]
        yield ("swap", i, hi)
    return i


def heap_sort(a):
    """Sortowanie przez kopcowanie: budujemy kopiec max i zdejmujemy maksimum."""
    n = len(a)
    for start in range(n // 2 - 1, -1, -1):
        yield from _sift_down(a, start, n)
    for end in range(n - 1, 0, -1):
        a[0], a[end] = a[end], a[0]
        yield ("swap", 0, end)
        yield from _sift_down(a, 0, end)


def _sift_down(a, root, size):
    while True:
        child = 2 * root + 1
        if child >= size:
            return
        if child + 1 < size:
            yield ("cmp", child, child + 1)
            if a[child + 1] > a[child]:
                child += 1
        yield ("cmp", root, child)
        if a[root] < a[child]:
            a[root], a[child] = a[child], a[root]
            yield ("swap", root, child)
            root = child
        else:
            return


# ---------------------------------------------------------------------------
# Rejestr algorytmów (nazwa -> funkcja + opis złożoności)
# ---------------------------------------------------------------------------

ALGORITHMS = {
    "Bąbelkowe (Bubble)": {
        "func": bubble_sort,
        "best": "O(n)", "avg": "O(n²)", "worst": "O(n²)", "memory": "O(1)", "stable": True,
    },
    "Przez wybór (Selection)": {
        "func": selection_sort,
        "best": "O(n²)", "avg": "O(n²)", "worst": "O(n²)", "memory": "O(1)", "stable": False,
    },
    "Przez wstawianie (Insertion)": {
        "func": insertion_sort,
        "best": "O(n)", "avg": "O(n²)", "worst": "O(n²)", "memory": "O(1)", "stable": True,
    },
    "Przez scalanie (Merge)": {
        "func": merge_sort,
        "best": "O(n log n)", "avg": "O(n log n)", "worst": "O(n log n)", "memory": "O(n)", "stable": True,
    },
    "Szybkie (Quick)": {
        "func": quick_sort,
        "best": "O(n log n)", "avg": "O(n log n)", "worst": "O(n²)", "memory": "O(log n)", "stable": False,
    },
    "Przez kopcowanie (Heap)": {
        "func": heap_sort,
        "best": "O(n log n)", "avg": "O(n log n)", "worst": "O(n log n)", "memory": "O(1)", "stable": False,
    },
}


# ---------------------------------------------------------------------------
# Dane wejściowe
# ---------------------------------------------------------------------------

DATA_KINDS = ["losowe", "posortowane", "odwrócone", "prawie posortowane"]


def generate_data(n, kind="losowe", seed=None):
    """Zwraca permutację liczb 1..n ułożoną zgodnie z rodzajem danych."""
    rng = random.Random(seed)
    data = list(range(1, n + 1))
    if kind == "losowe":
        rng.shuffle(data)
    elif kind == "posortowane":
        pass
    elif kind == "odwrócone":
        data.reverse()
    elif kind == "prawie posortowane":
        # ok. 5% losowych zamian sąsiednich elementów
        for _ in range(max(1, n // 20)):
            i = rng.randrange(n - 1) if n > 1 else 0
            if n > 1:
                data[i], data[i + 1] = data[i + 1], data[i]
    else:
        raise ValueError(f"Nieznany rodzaj danych: {kind}")
    return data


# ---------------------------------------------------------------------------
# Uruchamianie z liczeniem operacji
# ---------------------------------------------------------------------------


def run_counted(func, data):
    """
    Sortuje KOPIĘ danych podanym algorytmem.
    Zwraca słownik: wynik, liczba porównań, liczba zapisów, czas [s].
    Zamiana liczy się jako 2 zapisy, "set" jako 1 zapis.
    """
    a = list(data)
    comparisons = 0
    writes = 0
    start = time.perf_counter()
    for step in func(a):
        kind = step[0]
        if kind == "cmp":
            comparisons += 1
        elif kind == "swap":
            writes += 2
        else:  # "set"
            writes += 1
    elapsed = time.perf_counter() - start
    return {"result": a, "comparisons": comparisons, "writes": writes, "time": elapsed}
