"""
Testy poprawności algorytmów sortowania.

Uruchomienie:  python -m unittest -v test_sorting.py
"""

import random
import unittest

from sorting_algorithms import ALGORITHMS, DATA_KINDS, generate_data, run_counted

EDGE_CASES = {
    "pusta lista": [],
    "jeden element": [7],
    "dwa elementy": [2, 1],
    "duplikaty": [3, 1, 3, 2, 1, 3, 2],
    "same takie same": [5, 5, 5, 5, 5],
    "liczby ujemne": [0, -3, 8, -1, -10, 4],
    "posortowana": [1, 2, 3, 4, 5, 6],
    "odwrócona": [6, 5, 4, 3, 2, 1],
    "liczby zmiennoprzecinkowe": [2.5, -0.5, 3.14, 0.0, 1.1],
}


class TestCorrectness(unittest.TestCase):
    def test_edge_cases(self):
        for name, info in ALGORITHMS.items():
            for case, data in EDGE_CASES.items():
                with self.subTest(algorytm=name, przypadek=case):
                    self.assertEqual(run_counted(info["func"], data)["result"], sorted(data))

    def test_random_data(self):
        rng = random.Random(42)
        for name, info in ALGORITHMS.items():
            for _ in range(50):
                data = [rng.randint(-100, 100) for _ in range(rng.randint(0, 200))]
                with self.subTest(algorytm=name, dane=data[:10]):
                    self.assertEqual(run_counted(info["func"], data)["result"], sorted(data))

    def test_all_data_kinds(self):
        for name, info in ALGORITHMS.items():
            for kind in DATA_KINDS:
                data = generate_data(300, kind, seed=1)
                with self.subTest(algorytm=name, dane=kind):
                    self.assertEqual(run_counted(info["func"], data)["result"], sorted(data))

    def test_input_not_modified(self):
        data = [3, 1, 2]
        for info in ALGORITHMS.values():
            run_counted(info["func"], data)
        self.assertEqual(data, [3, 1, 2])


class TestStability(unittest.TestCase):
    """Algorytm stabilny zachowuje kolejność elementów o równych kluczach."""

    class Item:
        def __init__(self, key, tag):
            self.key, self.tag = key, tag

        def __lt__(self, other):
            return self.key < other.key

        def __gt__(self, other):
            return self.key > other.key

        def __le__(self, other):
            return self.key <= other.key

    def test_stable_algorithms(self):
        rng = random.Random(0)
        items = [self.Item(rng.randint(0, 5), i) for i in range(100)]
        expected = [it.tag for it in sorted(items, key=lambda it: it.key)]  # sorted() jest stabilne
        for name, info in ALGORITHMS.items():
            if not info["stable"]:
                continue
            with self.subTest(algorytm=name):
                result = run_counted(info["func"], items)["result"]
                self.assertEqual([it.tag for it in result], expected)


class TestOperationCounts(unittest.TestCase):
    """Sprawdzamy liczbę operacji w przypadkach, które da się policzyć ręcznie."""

    def test_bubble_on_sorted_is_linear(self):
        n = 100
        r = run_counted(ALGORITHMS["Bąbelkowe (Bubble)"]["func"], list(range(n)))
        self.assertEqual(r["comparisons"], n - 1)
        self.assertEqual(r["writes"], 0)

    def test_insertion_on_sorted_is_linear(self):
        n = 100
        r = run_counted(ALGORITHMS["Przez wstawianie (Insertion)"]["func"], list(range(n)))
        self.assertEqual(r["comparisons"], n - 1)

    def test_selection_always_quadratic(self):
        n = 100
        expected = n * (n - 1) // 2
        for kind in DATA_KINDS:
            r = run_counted(ALGORITHMS["Przez wybór (Selection)"]["func"], generate_data(n, kind, 1))
            self.assertEqual(r["comparisons"], expected)

    def test_bubble_on_reversed(self):
        n = 50
        r = run_counted(ALGORITHMS["Bąbelkowe (Bubble)"]["func"], list(range(n, 0, -1)))
        self.assertEqual(r["comparisons"], n * (n - 1) // 2)
        self.assertEqual(r["writes"], 2 * n * (n - 1) // 2)  # każda para jest zamieniana


class TestDataGenerator(unittest.TestCase):
    def test_is_permutation(self):
        for kind in DATA_KINDS:
            with self.subTest(dane=kind):
                self.assertEqual(sorted(generate_data(200, kind, seed=3)), list(range(1, 201)))

    def test_sorted_and_reversed(self):
        self.assertEqual(generate_data(5, "posortowane"), [1, 2, 3, 4, 5])
        self.assertEqual(generate_data(5, "odwrócone"), [5, 4, 3, 2, 1])

    def test_unknown_kind(self):
        with self.assertRaises(ValueError):
            generate_data(5, "coś innego")


if __name__ == "__main__":
    unittest.main(verbosity=2)
