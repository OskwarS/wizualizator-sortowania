"""
Pomiary wydajności algorytmów sortowania.

Uruchomienie:  python benchmark.py
Wyniki trafiają do folderu "wyniki/": plik CSV, tabela Markdown i wykresy PNG.
"""

import csv
import os
import statistics
import time

from sorting_algorithms import ALGORITHMS, DATA_KINDS, generate_data, run_counted

SIZES = [100, 250, 500, 1000, 2000]
REPEATS = 3            # każdy pomiar powtarzamy, bierzemy medianę czasu
KIND_COMPARE_N = 1000  # rozmiar do porównania rodzajów danych
OUT_DIR = "wyniki"


def measure():
    rows = []
    for kind in DATA_KINDS:
        for n in SIZES:
            for name, info in ALGORITHMS.items():
                times = []
                for rep in range(REPEATS):
                    data = generate_data(n, kind, seed=rep)
                    r = run_counted(info["func"], data)
                    assert r["result"] == sorted(data), f"{name} sortuje źle!"
                    times.append(r["time"])
                rows.append({
                    "dane": kind, "n": n, "algorytm": name,
                    "porownania": r["comparisons"], "zapisy": r["writes"],
                    "czas_ms": round(statistics.median(times) * 1000, 3),
                })
            # punkt odniesienia: wbudowane sorted() (Timsort, napisany w C)
            times = []
            for rep in range(REPEATS):
                data = generate_data(n, kind, seed=rep)
                t0 = time.perf_counter()
                sorted(data)
                times.append(time.perf_counter() - t0)
            rows.append({"dane": kind, "n": n, "algorytm": "sorted() – Timsort",
                         "porownania": "", "zapisy": "",
                         "czas_ms": round(statistics.median(times) * 1000, 3)})
            print(f"  gotowe: {kind:<20} n={n}")
    return rows


def save_csv(rows):
    path = os.path.join(OUT_DIR, "wyniki.csv")
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys(), delimiter=";")
        w.writeheader()
        w.writerows(rows)
    print(f"Zapisano {path}")


def save_markdown(rows):
    path = os.path.join(OUT_DIR, "tabele.md")
    lines = []
    for kind in DATA_KINDS:
        lines.append(f"\n### Dane: {kind}\n")
        lines.append("| Algorytm | " + " | ".join(f"n={n}" for n in SIZES) + " |")
        lines.append("|---|" + "---:|" * len(SIZES))
        names = list(ALGORITHMS) + ["sorted() – Timsort"]
        for name in names:
            cells = []
            for n in SIZES:
                r = next(x for x in rows if x["dane"] == kind and x["n"] == n and x["algorytm"] == name)
                cells.append(f"{r['czas_ms']:.2f} ms")
            lines.append(f"| {name} | " + " | ".join(cells) + " |")
        lines.append("")
        lines.append(f"Liczba porównań (dane: {kind}):\n")
        lines.append("| Algorytm | " + " | ".join(f"n={n}" for n in SIZES) + " |")
        lines.append("|---|" + "---:|" * len(SIZES))
        for name in ALGORITHMS:
            cells = [str(next(x for x in rows if x["dane"] == kind and x["n"] == n
                              and x["algorytm"] == name)["porownania"]) for n in SIZES]
            lines.append(f"| {name} | " + " | ".join(cells) + " |")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print(f"Zapisano {path}")


def save_charts(rows):
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        print("Brak matplotlib – pomijam wykresy (pip install matplotlib).")
        return

    def series(kind, name, field):
        return [next(x for x in rows if x["dane"] == kind and x["n"] == n
                     and x["algorytm"] == name)[field] for n in SIZES]

    # 1) czas od n, dane losowe
    fig, ax = plt.subplots(figsize=(8, 5))
    for name in list(ALGORITHMS) + ["sorted() – Timsort"]:
        ax.plot(SIZES, series("losowe", name, "czas_ms"), marker="o", label=name)
    ax.set_yscale("log")
    ax.set_xlabel("Rozmiar danych n")
    ax.set_ylabel("Czas [ms] (skala logarytmiczna)")
    ax.set_title("Czas sortowania – dane losowe")
    ax.grid(True, which="both", alpha=0.3)
    ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "czas_losowe.png"), dpi=150)
    plt.close(fig)

    # 2) liczba porównań od n, dane losowe + krzywe teoretyczne
    import math
    fig, ax = plt.subplots(figsize=(8, 5))
    for name in ALGORITHMS:
        ax.plot(SIZES, series("losowe", name, "porownania"), marker="o", label=name)
    ax.plot(SIZES, [n * n / 2 for n in SIZES], "k--", alpha=0.5, label="n²/2 (teoria)")
    ax.plot(SIZES, [n * math.log2(n) for n in SIZES], "k:", alpha=0.7, label="n·log₂n (teoria)")
    ax.set_xlabel("Rozmiar danych n")
    ax.set_ylabel("Liczba porównań")
    ax.set_title("Liczba porównań – dane losowe")
    ax.grid(True, alpha=0.3)
    ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "porownania_losowe.png"), dpi=150)
    plt.close(fig)

    # 3) wpływ rodzaju danych (n = KIND_COMPARE_N)
    fig, ax = plt.subplots(figsize=(10, 5))
    names = list(ALGORITHMS)
    width = 0.8 / len(DATA_KINDS)
    for k, kind in enumerate(DATA_KINDS):
        vals = [next(x for x in rows if x["dane"] == kind and x["n"] == KIND_COMPARE_N
                     and x["algorytm"] == name)["czas_ms"] for name in names]
        ax.bar([i + k * width for i in range(len(names))], vals, width, label=kind)
    ax.set_xticks([i + width * (len(DATA_KINDS) - 1) / 2 for i in range(len(names))])
    ax.set_xticklabels([n.split(" (")[1].rstrip(")") for n in names])
    ax.set_yscale("log")
    ax.set_ylabel("Czas [ms] (skala logarytmiczna)")
    ax.set_title(f"Wpływ rodzaju danych na czas (n = {KIND_COMPARE_N})")
    ax.grid(True, axis="y", which="both", alpha=0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "rodzaje_danych.png"), dpi=150)
    plt.close(fig)
    print(f"Zapisano wykresy w {OUT_DIR}/")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    print("Pomiary w toku...")
    rows = measure()
    save_csv(rows)
    save_markdown(rows)
    save_charts(rows)


if __name__ == "__main__":
    main()
