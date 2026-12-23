"""Računske vežbe PY2 – Primer 11: Fibonačijevi brojevi lenjo, funkcionalno

Beskonačan niz Fibonačijevih brojeva bez petlje koja ih sve računa
(PY2 str. 61):
- iterate je generator: vraća param, pa ga menja sa func, i tako bez kraja;
- next_fibonacci od para (x, y) pravi sledeći par (y, x + y);
- fibonacci_numbers uzima prvi broj iz svakog para;
- islice uzima samo prvih 10, pa se ostali nikad ne računaju.

Pravila: [T3] i [T7] u CLAUDE.md, knowledge/itertools.md
"""

from itertools import islice


def iterate(func, param):  # Kreira generator. Vraća vrednost samo kada je potrebna
    while True:
        yield param
        param = func(param)  # Kreira sledeći parametar na osnovu prethodnog


def next_fibonacci(pair):  # Funkcija koja računa sledeći broj na osnovu prethodna 2
    x, y = pair
    return (y, x + y)


def fibonacci_numbers():  # Definiše sve Fibonačijeve brojeve do ∞ (Lazy)
    return (x for x, _ in iterate(next_fibonacci, (0, 1)))


if __name__ == "__main__":
    print(list(islice(fibonacci_numbers(), 0, 10)))
    # očekivano: [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
