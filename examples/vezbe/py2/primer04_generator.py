"""Računske vežbe PY2 – Primer 4: lenjo izračunavanje sa yield

metoda je generator parnih brojeva od 2 do 98 (PY2 str. 17–18). yield vraća
jedan po jedan element, tek kad zatreba, umesto cele liste. Elementi se
uzimaju petljom for ili jedan po jedan sa next.

Pravila: [T3] u CLAUDE.md, knowledge/REFERENCE.md
"""


def metoda():
    for i in range(1, 100):
        if (i % 2 == 0):
            yield i


if __name__ == "__main__":
    for x in metoda():
        print(x, end=" ")
    print()
    # očekivano: 2 4 6 8 10 12 14 16 18 ... 98
    generator = metoda()
    print(next(generator), end=" ")
    print(next(generator), end=" ")
    print(next(generator), end=" ")
    print()
    # očekivano: 2 4 6
