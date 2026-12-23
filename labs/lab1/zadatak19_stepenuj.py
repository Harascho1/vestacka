"""Lab vežba 1 – Zadatak 19: stepenuj

Listu tuple-ova transformiše u listu brojeva: prvi element se stepenuje
drugim, rezultat trećim itd. do poslednjeg elementa tuple-a.
"""

import operator
from functools import reduce


def stepenuj(lista):
    return [reduce(operator.pow, t) for t in lista]


if __name__ == "__main__":
    print(stepenuj([(1, 4, 2), (2, 5, 1), (2, 2, 2, 2), (5,)]))
    # očekivano: [1, 32, 256, 5]
