"""Lab vežba 1 – Zadatak 1: parni

Lista brojeva se transformiše u rečnik parnih i neparnih brojeva.
"""


def transformacija(lista):
    return {
        "Parni": list(filter(lambda x: x % 2 == 0, lista)),
        "Neparni": list(filter(lambda x: x % 2 != 0, lista)),
    }


if __name__ == "__main__":
    print(transformacija([1, 7, 2, 4, 5]))
    # očekivano: {'Parni': [2, 4], 'Neparni': [1, 7, 5]}
