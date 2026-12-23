"""Lab vežba 1 – Zadatak 10: izbroj

Određuje ukupan broj elemenata liste u kojoj svaki element može biti broj
ili (proizvoljno ugnježdena) podlista. Podliste se broje rekurzivno.
"""


def izbroj(lista):
    return sum(izbroj(el) if isinstance(el, list) else 1 for el in lista)


if __name__ == "__main__":
    print(izbroj([1, [1, 3, [2, 4, 5, [5, 5], 4]], [2, 4], 4, 6]))
    # očekivano: 13
