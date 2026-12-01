"""Računske vežbe PY1 – Primer 4: proizvod dva broja koje unosi korisnik

Funkcija proizvod vraća proizvod dva broja (PY1 str. 41). Brojeve unosi
korisnik sa input, pa se string pretvara u broj sa int. Unos i ispis su u
bloku main, a funkcija samo računa.
"""


def proizvod(x, y):
    return x * y


if __name__ == "__main__":
    valX = input("Unesite vrednost za x: ")
    valY = input("Unesite vrednost za y: ")
    print(proizvod(int(valX), int(valY)))
    # očekivano za ulaz 5 i 6: 30
