"""Lab vežba 1 – Zadatak 13: izmeni

Elemente na parnim pozicijama uvećava za 1 (podlista pp), a elemente na
neparnim pozicijama umanjuje za 1 (podlista np). Vraća rečnik sa obe liste.
"""


def izmeni(lista):
    return {
        "pp": [x + 1 for x in lista[::2]],
        "np": [x - 1 for x in lista[1::2]],
    }


if __name__ == "__main__":
    print(izmeni([8, 6, 3, 1, 1]))
    # očekivano: {'pp': [9, 4, 2], 'np': [5, 0]}
