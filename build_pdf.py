"""
Generuje sprawozdanie w PDF:  python build_pdf.py  ->  Sprawozdanie.pdf
Wymaga: pip install "reportlab<5"
Dane autora uzupełnij poniżej.
"""

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (CondPageBreak, Image, KeepTogether, PageBreak, Paragraph, Preformatted,
                                SimpleDocTemplate, Spacer, Table, TableStyle)
from reportlab.lib.fonts import addMapping

# ------------------------------------------------------------ dane strony tytułowej
AUTHOR = "Imię i nazwisko"
ALBUM = "nr albumu: ......"
COURSE = "Algorytmy i struktury danych"
UNIVERSITY = "Nazwa uczelni / wydziału"
DATE = "grudzień 2026"
REPO_URL = "https://github.com/OskwarS/wizualizator-sortowania"

OUTPUT = "Sprawozdanie.pdf"

# ------------------------------------------------------------ czcionki (polskie znaki)
F = "C:/Windows/Fonts/"
pdfmetrics.registerFont(TTFont("Arial", F + "arial.ttf"))
pdfmetrics.registerFont(TTFont("Arial-Bold", F + "arialbd.ttf"))
pdfmetrics.registerFont(TTFont("Arial-Italic", F + "ariali.ttf"))
pdfmetrics.registerFont(TTFont("Arial-BoldItalic", F + "arialbi.ttf"))
pdfmetrics.registerFont(TTFont("Consolas", F + "consola.ttf"))
addMapping("Arial", 0, 0, "Arial")
addMapping("Arial", 1, 0, "Arial-Bold")
addMapping("Arial", 0, 1, "Arial-Italic")
addMapping("Arial", 1, 1, "Arial-BoldItalic")

ACCENT = colors.HexColor("#2f4b8f")
LIGHT = colors.HexColor("#eef2fa")

body = ParagraphStyle("body", fontName="Arial", fontSize=10.5, leading=15, alignment=TA_JUSTIFY,
                      spaceAfter=6)
bullet = ParagraphStyle("bullet", parent=body, leftIndent=14, bulletIndent=4, spaceAfter=3)
bullet2 = ParagraphStyle("bullet2", parent=bullet, leftIndent=28, bulletIndent=18)
h1 = ParagraphStyle("h1", fontName="Arial-Bold", fontSize=15, leading=19, textColor=ACCENT,
                    spaceBefore=14, spaceAfter=8, keepWithNext=1)
h2 = ParagraphStyle("h2", fontName="Arial-Bold", fontSize=12, leading=16, textColor=ACCENT,
                    spaceBefore=10, spaceAfter=5, keepWithNext=1)
caption = ParagraphStyle("caption", fontName="Arial-Italic", fontSize=9, leading=12,
                         alignment=TA_CENTER, textColor=colors.HexColor("#444444"), spaceAfter=10)
cell = ParagraphStyle("cell", fontName="Arial", fontSize=9, leading=11.5)
cell_b = ParagraphStyle("cell_b", parent=cell, fontName="Arial-Bold", textColor=colors.white)
code = ParagraphStyle("code", fontName="Consolas", fontSize=8.5, leading=11,
                      backColor=colors.HexColor("#f5f5f5"), borderPadding=6, leftIndent=6,
                      rightIndent=6, spaceBefore=4, spaceAfter=10)

story = []
fig_no = [0]


table_caption = ParagraphStyle("table_caption", parent=caption, spaceAfter=4)


def P(text, style=body):
    # Podpis tabeli: przenieś go NAD tabelę i trzymaj oba na jednej stronie.
    if style is caption and text.startswith("Tabela") and isinstance(story[-2], Table):
        spacer = story.pop()
        tbl = story.pop()
        story.append(KeepTogether([Paragraph(text, table_caption), tbl, spacer]))
        return
    if style is h1:  # rozdział zaczynaj od nowej strony, jeśli zostało mniej niż 7 cm
        story.append(CondPageBreak(7 * cm))
    story.append(Paragraph(text, style))


def bullets(items, style=bullet):
    for it in items:
        story.append(Paragraph(it, style, bulletText="•"))


def figure(path, text, width=16 * cm):
    from PIL import Image as PILImage
    w, h = PILImage.open(path).size
    img = Image(path, width=width, height=width * h / w)
    fig_no[0] += 1
    story.append(KeepTogether([Spacer(1, 4), img, Spacer(1, 4),
                               Paragraph(f"Rysunek {fig_no[0]}. {text}", caption)]))


def table(rows, col_widths, align_right_from=1, bold_cells=()):
    cell_r = ParagraphStyle("cell_r", parent=cell, alignment=2)
    data = [[Paragraph(str(c), cell_b) for c in rows[0]]]
    for r, row in enumerate(rows[1:], start=1):
        data.append([Paragraph(f"<b>{c}</b>" if (r, k) in bold_cells else str(c),
                               cell_r if k >= align_right_from else cell)
                     for k, c in enumerate(row)])
    t = Table(data, colWidths=col_widths, repeatRows=1, hAlign="CENTER")
    style = [
        ("BACKGROUND", (0, 0), (-1, 0), ACCENT),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#b8c2d8")),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]
    t.setStyle(TableStyle(style))
    story.append(t)
    story.append(Spacer(1, 8))


# =================================================================== STRONA TYTUŁOWA
story += [Spacer(1, 3 * cm),
          Paragraph(UNIVERSITY, ParagraphStyle("u", fontName="Arial", fontSize=13,
                                               alignment=TA_CENTER, leading=18)),
          Spacer(1, 0.4 * cm),
          Paragraph(COURSE, ParagraphStyle("c", fontName="Arial", fontSize=12, alignment=TA_CENTER,
                                           textColor=colors.HexColor("#555555"))),
          Spacer(1, 3 * cm),
          Paragraph("SPRAWOZDANIE Z PROJEKTU", ParagraphStyle(
              "s", fontName="Arial-Bold", fontSize=13, alignment=TA_CENTER, textColor=ACCENT)),
          Spacer(1, 0.6 * cm),
          Paragraph("Wizualizator i analiza porównawcza<br/>algorytmów sortowania", ParagraphStyle(
              "t", fontName="Arial-Bold", fontSize=24, leading=31, alignment=TA_CENTER)),
          Spacer(1, 1 * cm),
          Image("zrzuty/02_quick_w_trakcie.png", width=13 * cm, height=13 * cm * 620 / 1000),
          Spacer(1, 1.5 * cm),
          Paragraph(f"{AUTHOR}<br/>{ALBUM}<br/><br/>{DATE}", ParagraphStyle(
              "a", fontName="Arial", fontSize=12, leading=17, alignment=TA_CENTER)),
          Spacer(1, 0.8 * cm),
          Paragraph(f"Kod źródłowy: <link href='{REPO_URL}' color='#2f4b8f'><u>{REPO_URL}</u></link>",
                    ParagraphStyle("repo", fontName="Arial", fontSize=10.5, alignment=TA_CENTER)),
          PageBreak()]

# =================================================================== 1. CEL
P("1. Cel projektu", h1)
P("Celem projektu było opracowanie programu, który:")
bullets([
    "implementuje sześć klasycznych algorytmów sortowania,",
    "<b>wizualizuje</b> ich działanie krok po kroku w interfejsie graficznym,",
    "pozwala <b>zmierzyć i porównać</b> ich wydajność (czas, liczbę porównań, liczbę zapisów) "
    "dla danych o różnym rozmiarze i rodzaju.",
])
P("Na podstawie pomiarów oceniono, który algorytm sprawdza się najlepiej w danej sytuacji, "
  "oraz porównano wyniki z teoretyczną złożonością obliczeniową.")

# =================================================================== 2. PROBLEM
P("2. Opis problemu", h1)
P("Sortowanie polega na ułożeniu elementów ciągu w porządku niemalejącym. Jest to jedna z "
  "najczęściej wykonywanych operacji w informatyce: stanowi podstawę wyszukiwania binarnego, "
  "działania baz danych, usuwania duplikatów czy wielu algorytmów grafowych. Nie istnieje jeden "
  "algorytm najlepszy we wszystkich sytuacjach. Wybór zależy od:")
bullets([
    "rozmiaru danych <i>n</i>,",
    "początkowego uporządkowania danych,",
    "dostępnej pamięci,",
    "wymogu <b>stabilności</b> (czy elementy o równych kluczach zachowują wzajemną kolejność).",
])

# =================================================================== 3. ALGORYTMY
P("3. Wybrane algorytmy i uzasadnienie doboru", h1)
table([
    ["Algorytm", "Najlepszy", "Średni", "Najgorszy", "Pamięć", "Stabilny"],
    ["Bąbelkowe (Bubble)", "O(n)", "O(n²)", "O(n²)", "O(1)", "tak"],
    ["Przez wybór (Selection)", "O(n²)", "O(n²)", "O(n²)", "O(1)", "nie"],
    ["Przez wstawianie (Insertion)", "O(n)", "O(n²)", "O(n²)", "O(1)", "tak"],
    ["Przez scalanie (Merge)", "O(n log n)", "O(n log n)", "O(n log n)", "O(n)", "tak"],
    ["Szybkie (Quick)", "O(n log n)", "O(n log n)", "O(n²)", "O(log n)", "nie"],
    ["Przez kopcowanie (Heap)", "O(n log n)", "O(n log n)", "O(n log n)", "O(1)", "nie"],
], [4.6 * cm, 2.2 * cm, 2.2 * cm, 2.2 * cm, 2.0 * cm, 1.8 * cm], align_right_from=99)
P("Tabela 1. Złożoność czasowa i pamięciowa wybranych algorytmów.", caption)

P("Dlaczego te algorytmy?", h2)
bullets([
    "<b>Trzy algorytmy O(n²)</b> to proste metody porównawcze, z których każda działa inaczej: "
    "bąbelkowe zamienia sąsiadów, przez wybór szuka minimum, przez wstawianie wstawia element "
    "w posortowaną część. Pozwalają pokazać, że algorytmy o tej samej złożoności mogą zachowywać "
    "się bardzo różnie w zależności od danych.",
    "<b>Trzy algorytmy O(n log n)</b> reprezentują różne podejścia i struktury danych:",
])
bullets([
    "<i>merge sort</i>: metoda „dziel i zwyciężaj” z tablicą pomocniczą, gwarantowane "
    "O(n log n) i stabilność,",
    "<i>quick sort</i>: „dziel i zwyciężaj” z podziałem względem elementu osiowego (pivota), "
    "w praktyce zwykle najszybszy,",
    "<i>heap sort</i>: wykorzystuje strukturę <b>kopca binarnego</b>, gwarantuje O(n log n) "
    "bez dodatkowej pamięci.",
], bullet2)
bullets([
    "<b>Punktem odniesienia</b> jest wbudowana funkcja <font face='Consolas'>sorted()</font> "
    "języka Python (Timsort, hybryda merge sort i insertion sort zaimplementowana w C).",
])

P("Decyzje implementacyjne", h2)
bullets([
    "<b>Algorytmy jako generatory.</b> Każdy algorytm po każdej operacji zwraca (<font "
    "face='Consolas'>yield</font>) krok: porównanie <font face='Consolas'>(\"cmp\", i, j)</font>, "
    "zamianę <font face='Consolas'>(\"swap\", i, j)</font> lub zapis <font face='Consolas'>"
    "(\"set\", i, v)</font>. Ten sam kod służy do animacji w interfejsie i do zliczania operacji "
    "w pomiarach, więc wizualizacja pokazuje dokładnie ten algorytm, który jest mierzony.",
    "<b>Bubble sort z wczesnym zakończeniem:</b> jeśli w przejściu nie wykonano żadnej zamiany, "
    "tablica jest posortowana, co daje O(n) dla danych posortowanych.",
    "<b>Quick sort:</b> pivot to element środkowy, co chroni przed przypadkiem O(n²) dla danych "
    "posortowanych i odwróconych. Rekurencja wywoływana jest tylko dla mniejszej części, "
    "więc głębokość stosu wynosi O(log n).",
    "<b>Merge sort:</b> warunek <font face='Consolas'>&lt;=</font> przy scalaniu zapewnia "
    "stabilność.",
])
P("Przykład: sortowanie bąbelkowe zapisane jako generator kroków:")
story.append(Preformatted(
    '''def bubble_sort(a):
    n = len(a)
    for end in range(n - 1, 0, -1):
        swapped = False
        for i in range(end):
            yield ("cmp", i, i + 1)          # porównanie
            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]
                yield ("swap", i, i + 1)     # zamiana
                swapped = True
        if not swapped:                      # brak zamian -> koniec
            return''', code))

# =================================================================== 4. IMPLEMENTACJA
P("4. Implementacja", h1)
P("Program napisano w języku Python 3. Interfejs graficzny wykorzystuje bibliotekę tkinter "
  "(dostępną w standardowej instalacji), a wykresy bibliotekę matplotlib.")
P(f"<b>Kod źródłowy projektu</b> (wraz z instrukcją uruchomienia, wynikami pomiarów i tym "
  f"sprawozdaniem) jest dostępny w repozytorium GitHub: "
  f"<link href='{REPO_URL}' color='#2f4b8f'><u>{REPO_URL}</u></link>")
table([
    ["Plik", "Zawartość"],
    ["sorting_algorithms.py", "algorytmy sortowania, generator danych testowych, funkcja "
                              "run_counted zliczająca operacje"],
    ["visualizer.py", "interfejs graficzny (tkinter)"],
    ["test_sorting.py", "testy poprawności (unittest)"],
    ["benchmark.py", "pomiary wydajności, zapis CSV, tabele i wykresy (matplotlib)"],
], [4.6 * cm, 10.4 * cm], align_right_from=99)
P("Tabela 2. Struktura projektu.", caption)

P("Interfejs użytkownika", h2)
bullets([
    "wybór algorytmu, rodzaju danych (losowe, posortowane, odwrócone, prawie posortowane), "
    "rozmiaru danych (5–300) i szybkości animacji,",
    "przyciski: <i>Nowe dane</i>, <i>Start/Pauza</i>, <i>Krok</i> (praca krokowa), <i>Reset</i>,",
    "kolory słupków: <font color='#c9961a'><b>żółty</b></font> oznacza porównanie, "
    "<font color='#e4572e'><b>czerwony</b></font> zapis lub zamianę, "
    "<font color='#3a9a3e'><b>zielony</b></font> stan posortowany,",
    "licznik porównań, zapisów i kroków oraz złożoność wybranego algorytmu,",
    "<i>Porównaj wszystkie</i>: tabela wyników wszystkich algorytmów dla bieżących danych.",
])
figure("zrzuty/01_start.png", "Okno programu po uruchomieniu: losowe dane (n = 60), "
                              "u góry panel sterowania, na dole liczniki i legenda.")
figure("zrzuty/02_quick_w_trakcie.png",
       "Sortowanie szybkie w trakcie: lewa część tablicy jest już uporządkowana, "
       "trwa podział kolejnego fragmentu.")
figure("zrzuty/03_merge_w_trakcie.png",
       "Sortowanie przez scalanie w trakcie: widać posortowane podciągi "
       "(„schodki”), które są następnie scalane.")
figure("zrzuty/04_insertion_koniec.png",
       "Sortowanie przez wstawianie na danych prawie posortowanych (n = 100): "
       "tylko 104 porównania i 10 zapisów.")
figure("zrzuty/05_porownanie.png",
       "Okno „Porównaj wszystkie” dla losowych danych (n = 300).", width=13 * cm)

# =================================================================== 5. TESTY
P("5. Testy", h1)
P("5.1 Testy poprawności", h2)
P("Plik <font face='Consolas'>test_sorting.py</font> (moduł unittest). "
  "<b>Wynik: 12/12 testów zakończonych sukcesem.</b> Sprawdzono:")
bullets([
    "przypadki brzegowe: pusta lista, 1 element, 2 elementy, duplikaty, same jednakowe wartości, "
    "liczby ujemne, liczby zmiennoprzecinkowe, dane posortowane i odwrócone,",
    "50 losowych list (do 200 elementów) dla każdego algorytmu, z wynikiem porównanym "
    "z funkcją <font face='Consolas'>sorted()</font>,",
    "wszystkie rodzaje danych dla n = 300,",
    "brak modyfikacji danych wejściowych,",
    "<b>stabilność</b>: dla algorytmów oznaczonych jako stabilne sprawdzono zachowanie "
    "kolejności elementów o równych kluczach,",
    "<b>liczbę operacji</b> w przypadkach policzalnych ręcznie, np. bubble sort na danych "
    "posortowanych wykonuje dokładnie n−1 porównań, a selection sort zawsze n(n−1)/2.",
])
P("5.2 Testy wydajności", h2)
P("Plik <font face='Consolas'>benchmark.py</font>. Parametry pomiarów:")
bullets([
    "rozmiary danych: n = 100, 250, 500, 1000, 2000,",
    "4 rodzaje danych (losowe, posortowane, odwrócone, prawie posortowane – ok. 5% zamian "
    "sąsiednich elementów),",
    "każdy pomiar powtórzono 3 razy, przyjęto medianę czasu,",
    "mierzone wielkości: czas, liczba porównań, liczba zapisów (zamiana = 2 zapisy).",
])

# =================================================================== 6. WYNIKI
P("6. Wyniki", h1)
table([
    ["Algorytm", "n = 100", "n = 500", "n = 1000", "n = 2000"],
    ["Bąbelkowe", "0,75", "20,54", "84,85", "351,08"],
    ["Przez wybór", "0,43", "11,47", "44,86", "175,01"],
    ["Przez wstawianie", "0,56", "14,57", "60,51", "248,24"],
    ["Przez scalanie", "0,23", "1,62", "3,55", "8,09"],
    ["Szybkie", "0,13", "1,07", "2,31", "5,17"],
    ["Przez kopcowanie", "0,20", "1,43", "3,22", "7,31"],
    ["sorted() – Timsort (C)", "0,00", "0,03", "0,06", "0,13"],
], [5 * cm, 2.5 * cm, 2.5 * cm, 2.5 * cm, 2.5 * cm], bold_cells={(5, 4)})
P("Tabela 3. Czas sortowania [ms] dla danych losowych.", caption)

table([
    ["Algorytm", "n = 100", "n = 500", "n = 1000", "n = 2000"],
    ["Bąbelkowe", "4 929", "124 254", "498 015", "1 994 814"],
    ["Przez wybór", "4 950", "124 750", "499 500", "1 999 000"],
    ["Przez wstawianie", "2 388", "61 070", "242 742", "973 847"],
    ["Przez scalanie", "541", "3 839", "8 694", "19 430"],
    ["Szybkie", "611", "5 074", "10 668", "23 935"],
    ["Przez kopcowanie", "1 033", "7 408", "16 903", "37 688"],
], [5 * cm, 2.5 * cm, 2.5 * cm, 2.5 * cm, 2.5 * cm])
P("Tabela 4. Liczba porównań dla danych losowych.", caption)

table([
    ["Algorytm", "losowe", "posortowane", "odwrócone", "prawie posort."],
    ["Bąbelkowe", "84,85", "0,10", "112,75", "0,34"],
    ["Przez wybór", "44,86", "43,82", "44,79", "43,94"],
    ["Przez wstawianie", "60,51", "0,12", "121,23", "0,14"],
    ["Przez scalanie", "3,55", "2,93", "3,01", "2,91"],
    ["Szybkie", "2,31", "1,35", "1,96", "1,42"],
    ["Przez kopcowanie", "3,22", "3,31", "2,98", "3,31"],
], [5 * cm, 2.5 * cm, 2.5 * cm, 2.5 * cm, 2.5 * cm],
    bold_cells={(1, 2), (3, 2), (3, 4)})
P("Tabela 5. Czas sortowania [ms] dla n = 1000 w zależności od rodzaju danych.", caption)

figure("wyniki/czas_losowe.png", "Czas sortowania w funkcji rozmiaru danych (dane losowe, "
                                 "skala logarytmiczna).", width=14 * cm)
figure("wyniki/porownania_losowe.png", "Liczba porównań w funkcji rozmiaru danych na tle "
                                       "krzywych teoretycznych n²/2 i n·log<sub>2</sub>n.",
       width=14 * cm)
figure("wyniki/rodzaje_danych.png", "Wpływ rodzaju danych na czas sortowania (n = 1000, "
                                    "skala logarytmiczna).", width=16 * cm)
P("Uwaga: czasy bezwzględne zależą od komputera, na którym wykonano pomiary. Pełne wyniki "
  "zapisano w plikach <font face='Consolas'>wyniki/wyniki.csv</font> oraz "
  "<font face='Consolas'>wyniki/tabele.md</font>.")

# =================================================================== 7. ANALIZA
P("7. Analiza i ocena wyników", h1)
items = [
    "<b>Zgodność z teorią.</b> Dwukrotny wzrost n (1000 → 2000) zwiększa czas algorytmów O(n²) "
    "ok. 4 razy (np. bubble sort: 84,85 → 351,08 ms, ×4,1). Dla algorytmów O(n log n) wzrost "
    "wynosi ok. 2,2 razy (np. quick sort: 2,31 → 5,17 ms), co odpowiada stosunkowi "
    "2·log(2000)/log(1000) ≈ 2,2. Liczba porównań selection sort wynosi dokładnie "
    "n(n−1)/2 = 1 999 000 dla n = 2000.",
    "<b>Algorytmy O(n log n) wygrywają dla dużych danych.</b> Dla n = 2000 i danych losowych "
    "quick sort jest ok. 68 razy szybszy od bubble sort, a różnica rośnie wraz z n.",
    "<b>Najszybszy w praktyce był quick sort</b>, mimo że wykonuje więcej porównań niż merge "
    "sort (23 935 wobec 19 430). Działa w miejscu i nie kopiuje podtablic, więc ma mniejszy "
    "narzut.",
    "<b>Heap sort</b> wykonuje najwięcej porównań spośród szybkich algorytmów (ok. "
    "2·n·log n), ale gwarantuje O(n log n) bez dodatkowej pamięci.",
    "<b>Rodzaj danych ma ogromne znaczenie:</b> insertion i bubble sort na danych posortowanych "
    "i prawie posortowanych działają w czasie liniowym i są wtedy <b>szybsze od wszystkich "
    "algorytmów O(n log n)</b>. Dane odwrócone to ich najgorszy przypadek. Selection sort "
    "zawsze wykonuje tyle samo porównań, bo nie korzysta z uporządkowania danych. Merge i heap "
    "sort są przewidywalne: ich czas prawie nie zależy od danych.",
    "<b>Insertion sort jest najlepszym z prostych algorytmów:</b> wykonuje średnio ok. 2 razy "
    "mniej porównań niż bubble sort (973 847 wobec 1 994 814 dla n = 2000). Dlatego "
    "wykorzystuje się go w algorytmach hybrydowych (Timsort, introsort) do sortowania małych "
    "fragmentów.",
    "<b>Funkcja sorted() jest kilkadziesiąt razy szybsza</b> od najlepszej implementacji w "
    "czystym Pythonie. Wynika to z implementacji w C (brak narzutu interpretera) oraz z "
    "wykorzystania naturalnie posortowanych fragmentów danych przez Timsort.",
]
for i, it in enumerate(items, 1):
    story.append(Paragraph(it, bullet, bulletText=f"{i}."))

P("Ograniczenia pomiarów", h2)
bullets([
    "Implementacje oparte na generatorach mają stały narzut na każdą operację. Bezwzględne "
    "czasy są więc zawyżone, ale proporcje i trendy między algorytmami pozostają wiarygodne. "
    "Dlatego mierzono również liczbę operacji, która nie zależy od sprzętu.",
    "Pomiary wykonano dla n ≤ 2000, ponieważ dla większych n algorytmy O(n²) działają "
    "bardzo długo.",
])

# =================================================================== 8. WNIOSKI
P("8. Wnioski – kiedy który algorytm?", h1)
table([
    ["Sytuacja", "Zalecany algorytm"],
    ["Duże, losowe dane", "quick sort (najszybszy w praktyce)"],
    ["Potrzebna gwarancja czasu i stabilność", "merge sort"],
    ["Gwarancja czasu i mało pamięci", "heap sort"],
    ["Dane prawie posortowane, małe n", "insertion sort"],
    ["Nauka, wizualizacja", "bubble sort, selection sort (w praktyce nie stosuje się ich)"],
    ["Program produkcyjny w Pythonie", "wbudowane sorted() / list.sort()"],
], [7 * cm, 8 * cm], align_right_from=99)
P("Tabela 6. Zalecany wybór algorytmu w zależności od sytuacji.", caption)
P("Projekt potwierdził, że złożoność teoretyczna dobrze przewiduje zachowanie algorytmów dla "
  "dużych n. Przy wyborze metody trzeba jednak uwzględnić charakter danych, wymagania pamięciowe "
  "i stabilność. Wizualizacja pomaga zrozumieć, <i>dlaczego</i> tak jest: widać na przykład, że "
  "insertion sort na prawie posortowanych danych wykonuje zaledwie kilka ruchów, podczas gdy "
  "selection sort zawsze przegląda całą nieposortowaną część tablicy.")


# =================================================================== budowanie
def footer(canvas, doc):
    if doc.page == 1:
        return
    canvas.saveState()
    canvas.setFont("Arial", 8.5)
    canvas.setFillColor(colors.HexColor("#777777"))
    canvas.drawString(2 * cm, 1.2 * cm, "Wizualizator i analiza porównawcza algorytmów sortowania")
    canvas.drawRightString(A4[0] - 2 * cm, 1.2 * cm, f"{doc.page}")
    canvas.restoreState()


doc = SimpleDocTemplate(OUTPUT, pagesize=A4, leftMargin=2 * cm, rightMargin=2 * cm,
                        topMargin=2 * cm, bottomMargin=2 * cm,
                        title="Wizualizator i analiza porównawcza algorytmów sortowania",
                        author=AUTHOR)
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print(f"Zapisano {OUTPUT}")
