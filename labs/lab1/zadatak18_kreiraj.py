"""Lab vežba 1 – Zadatak 18: kreiraj

Od liste podlisti kreira listu u kojoj je svaki element razlika susednih
podlisti: elementi prethodne podliste koji se ne nalaze u sledećoj.
"""


def kreiraj(lista):
    return [[x for x in a if x not in b] for a, b in zip(lista, lista[1:])]


if __name__ == "__main__":
    print(kreiraj([[1, 2, 3], [2, 4, 5], [4, 5, 6, 7], [1, 5]]))
    # očekivano: [[1, 3], [2], [4, 6, 7]]
