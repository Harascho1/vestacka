"""Računske vežbe PY2 – Primer 1: rekurzija glave i repna rekurzija

Faktorijel na dva načina (PY2 str. 4). factorial množi posle rekurzivnog
poziva (rekurzija glave). factorialRR nosi međurezultat u argumentu acc, pa je
rekurzivni poziv poslednja operacija (repna rekurzija).

Python ne optimizuje repnu rekurziju ([F5], str. 5), pa obe verzije padaju sa
RecursionError za n oko 1000. Zato se obilazak grafa piše petljom, a repna
rekurzija bez ograničenja je u primer10_tail_recursive.py.
"""


# Verzija sa rekurzijom glave (head recursion)
def factorial(n):
    if n == 0:
        return 1
    else:
        return factorial(n - 1) * n


# Verzija sa repnom rekurzijom (tail recursion, bez optimizacije)
def factorialRR(n, acc=1):
    if n == 0:
        return acc
    else:
        return factorialRR(n - 1, acc * n)


if __name__ == "__main__":
    print(factorial(5))
    # očekivano: 120
    print(factorialRR(5))
    # očekivano: 120
