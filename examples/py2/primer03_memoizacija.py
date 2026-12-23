"""Računske vežbe PY2 – Primer 3: memoizacija

Fibonačijevi brojevi sa memoizacijom i bez nje (PY2 str. 15–16).
fibonacciMemo pamti već izračunate vrednosti u rečniku memo, pa svaku računa
jednom. fibonacci računa iste vrednosti iznova, pa fibonacci(40) traje oko
40 s (na slajdu 41.27 s), a fibonacciMemo(40) je trenutan.

Napomena: memo je podrazumevani argument (memo = {}). Takav rečnik se pravi
jednom i deli se između svih poziva, pa funkcija menja stanje van sebe i nije
čista ([F2]). Primer to koristi namerno. U rešenjima se memoizacija radi sa
functools.cache (primer08_cache.py).

Pravila: knowledge/pravila/funkcionalni_stil.md
"""


def fibonacciMemo(n, memo={}):
    if (n <= 1):
        memo[n] = n
        return n
    else:
        if ((n - 1) in memo.keys()):
            nm1 = memo[n - 1]
        else:
            nm1 = fibonacciMemo(n - 1, memo)
            memo[n - 1] = nm1
        if ((n - 2) in memo.keys()):
            nm2 = memo[n - 2]
        else:
            nm2 = fibonacciMemo(n - 2, memo)
            memo[n - 2] = nm2
        return nm1 + nm2


def fibonacci(n):
    if (n <= 1):
        return n
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)


if __name__ == "__main__":
    print(fibonacciMemo(40))
    # očekivano: 102334155
    print(fibonacciMemo(200))
    # očekivano: 280571172992510140037611932413038677189525
    print(fibonacci(20))
    # očekivano: 6765 (na slajdu je fibonacci(40), ali to traje oko 40 s)
