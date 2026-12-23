"""Lab vežba 1 – Zadatak 5: brojel

Broji koliko elemenata ima svaka podlista. Ako element nije podlista,
vraća se -1.

Primer iz PDF-a prosleđuje podliste kao zasebne argumente, pa funkcija
prima promenljiv broj argumenata (*args).
"""


def brojel(*elementi):
    return [len(x) if isinstance(x, list) else -1 for x in elementi]


def brojellista(lista):
    return [len(x) if isinstance(x, list) else -1 for x in lista]


if __name__ == "__main__":
    print(brojel([1, 2], [3, 4, 5], "el", ["1", 1]))
    print(brojellista([[1, 2], [3, 4, 5], "el", ["1", 1]]))
    # očekivano: [2, 3, -1, 2]
