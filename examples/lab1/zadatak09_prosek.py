"""Lab vežba 1 – Zadatak 9: prosek

Za svaku podlistu prosleđene liste vraća aritmetičku sredinu njenih
vrednosti.
"""


def prosek(niz):
    return [sum(podniz) / len(podniz) for podniz in niz]


# Alternativno resenje
def prosekList(niz):
    return list(sum(podniz) / len(podniz) for podniz in niz)


if __name__ == "__main__":
    print(prosek([[1, 4, 6, 2], [4, 6, 2, 7], [3, 5], [5, 6, 2, 7]]))
    # print(prosekList([[1, 4, 6, 2], [4, 6, 2, 7], [3, 5], [5, 6, 2, 7]]))
    # očekivano: [3.25, 4.75, 4.0, 5.0]
