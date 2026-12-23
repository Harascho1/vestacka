"""Računske vežbe PY2 – Primer 9: functools.partial

partial pravi novu funkciju od postojeće, sa unapred zadatim delom argumenata
(PY2 str. 49). Ostali argumenti se daju pri pozivu, slično kao kod curry.

Napomena: metoda štampa, jer primer pokazuje koji su argumenti stigli. U
rešenjima je print samo u bloku main ([F3]).
"""

from functools import partial


def metoda(p, q):
    print(f"{p}, {q}")


if __name__ == "__main__":
    proba = partial(metoda, 10)
    proba(50)
    # očekivano: 10, 50
    proba = partial(metoda, 2, 6)
    proba()
    # očekivano: 2, 6
