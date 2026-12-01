"""Lab vežba 1 – Zadatak 8: izmeni

Svaki n-ti element liste zamenjuje sumom elemenata originalne liste od
prvog do n-tog (kumulativna suma).
"""

from itertools import accumulate


def izmeni(lista):
    return list(accumulate(lista))


if __name__ == "__main__":
    print(izmeni([1, 2, 4, 7, 9]))
    # očekivano: [1, 3, 7, 14, 23]
