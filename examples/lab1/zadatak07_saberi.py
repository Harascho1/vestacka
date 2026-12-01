"""Lab vežba 1 – Zadatak 7: saberi

Listu tuple vrednosti transformiše u listu brojeva dobijenih sabiranjem
elemenata svakog tuple-a.

Napomena: u primeru iz PDF-a funkcija je pozvana kao `operacija`, ali tekst
zadatka traži ime `saberi`.
"""

from functools import reduce


def saberi(lista):
    return list(map(sum, lista))


def saberiReduce(lista):
    return [reduce(lambda x, y: x + y, podlista) for podlista in lista]


if __name__ == "__main__":
    print(saberi([(1, 4, 6), (2, 4), (4, 1)]))
    print(saberiReduce([(1, 4, 6), (2, 4), (4, 1)]))
    # očekivano: [11, 6, 5]
