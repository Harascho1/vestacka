"""Lab vežba 1 – Zadatak 4: zbir

Kreira novu listu čiji su elementi zbirovi susednih elemenata liste.
"""

from itertools import pairwise


def zbir(lista):
    return [a + b for a, b in pairwise(lista)]


if __name__ == "__main__":
    print(zbir([1, 2, 3, 4, 5]))
    # očekivano: [3, 5, 7, 9]
