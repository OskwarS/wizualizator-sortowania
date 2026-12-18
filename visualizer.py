"""
Wizualizator algorytmów sortowania (tkinter).

Uruchomienie:  python visualizer.py
"""

import tkinter as tk
from tkinter import ttk

from sorting_algorithms import ALGORITHMS, DATA_KINDS, generate_data, run_counted

COLORS = {
    "bg": "#1e1e2e",
    "bar": "#5b8def",
    "cmp": "#f2c14e",   # porównywane elementy
    "write": "#e4572e",  # zamieniane / zapisywane elementy
    "done": "#4caf50",  # posortowane
}
FRAME_DELAY_MS = 30  # odstęp między klatkami animacji


class SortingVisualizer:
    def __init__(self, root):
        self.root = root
        root.title("Wizualizator algorytmów sortowania")
        root.geometry("1000x620")
        root.minsize(760, 480)

        self.data = []
        self.bars = []
        self.highlighted = []
        self.generator = None
        self.running = False
        self.comparisons = 0
        self.writes = 0
        self.steps = 0

        self._build_controls()
        self._build_canvas()
        self._build_status()
        self.new_data()

    # ------------------------------------------------------------------ UI
    def _build_controls(self):
        bar = ttk.Frame(self.root, padding=8)
        bar.pack(side=tk.TOP, fill=tk.X)

        ttk.Label(bar, text="Algorytm:").grid(row=0, column=0, sticky="w")
        self.algo_var = tk.StringVar(value=list(ALGORITHMS)[0])
        algo = ttk.Combobox(bar, textvariable=self.algo_var, values=list(ALGORITHMS),
                            state="readonly", width=28)
        algo.grid(row=0, column=1, padx=(4, 12))
        algo.bind("<<ComboboxSelected>>", lambda e: self.reset_to_original())

        ttk.Label(bar, text="Dane:").grid(row=0, column=2, sticky="w")
        self.kind_var = tk.StringVar(value=DATA_KINDS[0])
        kind = ttk.Combobox(bar, textvariable=self.kind_var, values=DATA_KINDS,
                            state="readonly", width=18)
        kind.grid(row=0, column=3, padx=(4, 12))
        kind.bind("<<ComboboxSelected>>", lambda e: self.new_data())

        ttk.Label(bar, text="Rozmiar:").grid(row=0, column=4, sticky="w")
        self.size_var = tk.IntVar(value=60)
        size = ttk.Scale(bar, from_=5, to=300, variable=self.size_var, length=130,
                         command=lambda v: self.size_label.config(text=str(int(float(v)))))
        size.grid(row=0, column=5)
        size.bind("<ButtonRelease-1>", lambda e: self.new_data())  # nowe dane po puszczeniu
        self.size_label = ttk.Label(bar, text="60", width=4)
        self.size_label.grid(row=0, column=6)

        ttk.Label(bar, text="Szybkość:").grid(row=0, column=7, sticky="w", padx=(8, 0))
        self.speed_var = tk.IntVar(value=4)
        ttk.Scale(bar, from_=1, to=10, variable=self.speed_var, length=110).grid(row=0, column=8)

        buttons = ttk.Frame(self.root, padding=(8, 0, 8, 8))
        buttons.pack(side=tk.TOP, fill=tk.X)
        self.btn_new = ttk.Button(buttons, text="Nowe dane", command=self.new_data)
        self.btn_start = ttk.Button(buttons, text="▶ Start", command=self.toggle_run)
        self.btn_step = ttk.Button(buttons, text="Krok", command=self.single_step)
        self.btn_reset = ttk.Button(buttons, text="Reset", command=self.reset_to_original)
        self.btn_compare = ttk.Button(buttons, text="Porównaj wszystkie",
                                      command=self.compare_all)
        for b in (self.btn_new, self.btn_start, self.btn_step, self.btn_reset, self.btn_compare):
            b.pack(side=tk.LEFT, padx=(0, 6))

        self.info_label = ttk.Label(buttons, text="", foreground="#555")
        self.info_label.pack(side=tk.RIGHT)
        self.algo_var.trace_add("write", lambda *a: self._update_info())

    def _build_canvas(self):
        self.canvas = tk.Canvas(self.root, bg=COLORS["bg"], highlightthickness=0)
        self.canvas.pack(fill=tk.BOTH, expand=True, padx=8)
        self.canvas.bind("<Configure>", lambda e: self.draw_all())

    def _build_status(self):
        status = ttk.Frame(self.root, padding=8)
        status.pack(side=tk.BOTTOM, fill=tk.X)
        self.status_label = ttk.Label(status, text="", font=("Segoe UI", 10))
        self.status_label.pack(side=tk.LEFT)
        legend = ttk.Frame(status)
        legend.pack(side=tk.RIGHT)
        for color, text in ((COLORS["cmp"], "porównanie"), (COLORS["write"], "zapis/zamiana"),
                            (COLORS["done"], "posortowane")):
            tk.Label(legend, bg=color, width=2).pack(side=tk.LEFT, padx=(10, 3))
            ttk.Label(legend, text=text).pack(side=tk.LEFT)

    def _update_info(self):
        info = ALGORITHMS[self.algo_var.get()]
        self.info_label.config(
            text=f"najlepszy {info['best']} | średni {info['avg']} | najgorszy {info['worst']} | "
                 f"pamięć {info['memory']} | {'stabilny' if info['stable'] else 'niestabilny'}")

    def _update_status(self):
        self.status_label.config(
            text=f"Porównania: {self.comparisons}    Zapisy: {self.writes}    "
                 f"Kroki: {self.steps}    n = {len(self.data)}")

    # ------------------------------------------------------------ rysowanie
    def _bar_geometry(self, i, value):
        w = max(self.canvas.winfo_width(), 1)
        h = max(self.canvas.winfo_height(), 1)
        n = len(self.data)
        bar_w = w / n
        max_v = max(self.original) if self.original else 1
        bar_h = (value / max_v) * (h - 20)
        gap = 1 if bar_w > 3 else 0
        return (i * bar_w + gap, h - bar_h, (i + 1) * bar_w - gap, h)

    def draw_all(self, color=None):
        self.canvas.delete("all")
        self.bars = [
            self.canvas.create_rectangle(*self._bar_geometry(i, v), width=0,
                                         fill=color or COLORS["bar"])
            for i, v in enumerate(self.data)
        ]
        self.highlighted = []

    def _redraw_bar(self, i):
        self.canvas.coords(self.bars[i], *self._bar_geometry(i, self.data[i]))

    def _highlight(self, indices, color):
        for i in indices:
            self.canvas.itemconfig(self.bars[i], fill=color)
        self.highlighted.extend(indices)

    def _clear_highlight(self):
        for i in self.highlighted:
            self.canvas.itemconfig(self.bars[i], fill=COLORS["bar"])
        self.highlighted = []

    # ------------------------------------------------------------- logika
    def new_data(self):
        self.stop()
        self.original = generate_data(int(self.size_var.get()), self.kind_var.get())
        self.reset_to_original()

    def reset_to_original(self):
        self.stop()
        self.data = list(self.original)
        self.generator = None
        self.comparisons = self.writes = self.steps = 0
        self._update_info()
        self._update_status()
        self.draw_all()

    def _ensure_generator(self):
        if self.generator is None:
            func = ALGORITHMS[self.algo_var.get()]["func"]
            self.generator = func(self.data)

    def _apply_step(self):
        """Wykonuje jeden krok algorytmu. Zwraca False, gdy algorytm się skończył."""
        try:
            step = next(self.generator)
        except StopIteration:
            return False
        self._clear_highlight()
        kind, i, j = step
        self.steps += 1
        if kind == "cmp":
            self.comparisons += 1
            self._highlight([i, j], COLORS["cmp"])
        elif kind == "swap":
            self.writes += 2
            self._redraw_bar(i)
            self._redraw_bar(j)
            self._highlight([i, j], COLORS["write"])
        else:  # "set"
            self.writes += 1
            self._redraw_bar(i)
            self._highlight([i], COLORS["write"])
        return True

    def toggle_run(self):
        if self.running:
            self.stop()
            return
        if self.generator is None and self.data == sorted(self.data) and self.steps:
            self.reset_to_original()
        self._ensure_generator()
        self.running = True
        self.btn_start.config(text="⏸ Pauza")
        self._tick()

    def stop(self):
        self.running = False
        if hasattr(self, "btn_start"):
            self.btn_start.config(text="▶ Start")

    def single_step(self):
        if self.running:
            return
        self._ensure_generator()
        if not self._apply_step():
            self._finish()
        self._update_status()

    def _tick(self):
        if not self.running:
            return
        steps_per_frame = 2 ** (int(self.speed_var.get()) - 1)  # 1, 2, 4, ... 512
        for _ in range(steps_per_frame):
            if not self._apply_step():
                self._update_status()
                self._finish()
                return
        self._update_status()
        self.root.after(FRAME_DELAY_MS, self._tick)

    def _finish(self):
        self.stop()
        self.generator = None
        self._clear_highlight()
        self._sweep(0)

    def _sweep(self, i):
        """Animacja końcowa: słupki kolejno zmieniają kolor na zielony."""
        chunk = max(1, len(self.bars) // 60)
        for k in range(i, min(i + chunk, len(self.bars))):
            self.canvas.itemconfig(self.bars[k], fill=COLORS["done"])
        if i + chunk < len(self.bars):
            self.root.after(10, self._sweep, i + chunk)

    # -------------------------------------------------------- porównanie
    def compare_all(self):
        """Uruchamia wszystkie algorytmy (bez animacji) na bieżących danych."""
        win = tk.Toplevel(self.root)
        win.title(f"Porównanie – n = {len(self.original)}, dane: {self.kind_var.get()}")
        cols = ("alg", "cmp", "wr", "time", "worst")
        tree = ttk.Treeview(win, columns=cols, show="headings", height=len(ALGORITHMS))
        headers = ("Algorytm", "Porównania", "Zapisy", "Czas [ms]", "Najgorszy przypadek")
        widths = (220, 110, 110, 100, 150)
        for c, h, w in zip(cols, headers, widths):
            tree.heading(c, text=h)
            tree.column(c, width=w, anchor="e" if c != "alg" else "w")
        results = []
        for name, info in ALGORITHMS.items():
            r = run_counted(info["func"], self.original)
            results.append((r["comparisons"], name, r, info))
        for _, name, r, info in sorted(results, key=lambda x: x[0]):
            tree.insert("", tk.END, values=(name, r["comparisons"], r["writes"],
                                            f"{r['time'] * 1000:.2f}", info["worst"]))
        tree.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
        ttk.Label(win, text="Posortowane rosnąco wg liczby porównań.").pack(pady=(0, 10))


def main():
    root = tk.Tk()
    try:
        ttk.Style().theme_use("vista")
    except tk.TclError:
        pass
    SortingVisualizer(root)
    root.mainloop()


if __name__ == "__main__":
    main()
