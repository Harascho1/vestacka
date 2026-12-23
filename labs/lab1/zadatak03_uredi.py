"""Lab vežba 1 – Zadatak 3: uredi

Prvih n elemenata uvećava za zadatu vrednost, a preostale umanjuje za tu
istu vrednost.
"""


def uredi(lista, n, vrednost):
    return list(map(lambda x: x + vrednost, lista[:n])) + list(
        map(lambda x: x - vrednost, lista[n:])
    )


if __name__ == "__main__":
    print(uredi([1, 2, 3, 4, 5], 3, 1))
    # očekivano: [2, 3, 4, 3, 4]
