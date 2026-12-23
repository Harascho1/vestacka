"""Lab vežba 1 – Zadatak 17: kreiraj

Kreira listu tuple-ova (i, (0 + 1 + ... + i) ** 2).

Napomena: tekst kaže "listu N tuple objekata", ali primer kreiraj(4) vraća
5 tuple-ova (indeksi 0..N). Rešenje prati primer.
"""


def kreiraj(n):
    return [(i, sum(range(i + 1)) ** 2) for i in range(n + 1)]


if __name__ == "__main__":
    print(kreiraj(4))
    # očekivano: [(0, 0), (1, 1), (2, 9), (3, 36), (4, 100)]
