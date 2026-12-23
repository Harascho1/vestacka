"""Računske vežbe PY2 – Primer 8: functools.cache i lru_cache

Memoizacija dekoratorom (PY2 str. 47–48). @cache pamti svaki rezultat, pa se
fibonacci(n) računa jednom za svako n. @lru_cache(maxsize=32, typed=True)
pamti najviše 32 rezultata, a typed=True čuva 3 i 3.0 kao različite ključeve.

Na slajdu je i oblik bez dekoratora: fibonacci = cache(fibonacci), odnosno
fibonacci = lru_cache(32, True)(fibonacci).

Napomena: slajd odmah poziva fibonacci(1300). Sa praznim kešom rekurzija ide
1300 nivoa duboko, a Python dozvoljava oko 1000 ([F5]), pa poziv pada sa
RecursionError. Zato se keš prvo napuni sa fibonacci(650). Posle toga
fibonacci(1300) silazi samo do 650, jer su manje vrednosti već zapamćene.

Pravila: [T5] u CLAUDE.md, knowledge/pravila/opste.md (importi)
"""

from functools import cache
from functools import lru_cache


@cache
def fibonacci(n):
    if (n <= 1):
        return n
    else:
        return (fibonacci(n - 1) +
                fibonacci(n - 2))


@lru_cache(maxsize=32, typed=True)
def fibLRUD(n):
    if (n <= 1):
        return n
    else:
        return (fibLRUD(n - 1) + fibLRUD(n - 2))


if __name__ == "__main__":
    fibonacci(650)  # puni keš, da rekurzija ne pređe granicu od oko 1000 nivoa
    print(fibonacci(1300))
    # očekivano: 21599680283161715807847052... (272 cifre)
    fibLRUD(650)
    print(fibLRUD(1300))
    # očekivano: isti broj
