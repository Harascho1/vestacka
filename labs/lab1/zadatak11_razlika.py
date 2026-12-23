"""Lab vežba 1 – Zadatak 11: razlika

Kreira novu listu čiji su elementi razlike susednih elemenata liste
(prethodni minus sledeći).
"""

from itertools import pairwise


def razlika(lista):
    return [a - b for a, b in zip(lista, lista[1:])]


def razlikaPairWise(lista):
    return [a - b for a, b in pairwise(lista)]


if __name__ == "__main__":
    print(razlika([8, 5, 3, 1, 1]))
    print(razlikaPairWise([8, 5, 3, 1, 1]))
    # očekivano: [3, 2, 2, 0]
