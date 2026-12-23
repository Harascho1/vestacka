"""Računske vežbe PY2 – Primer 10: repna rekurzija sa bibliotekom tail-recursive

Python ne optimizuje repnu rekurziju, pa factorialRR iz primer01_faktorijel.py
pada za n oko 1000. Biblioteka tail-recursive to rešava (PY2 str. 40–41):
dekorator @tail_recursive, a rekurzivni poziv se piše kao
factorialRR.tail_call(...). Broj rekurzivnih poziva tada nije ograničen.

Biblioteka nije u standardnoj biblioteci: pip install tail-recursive ([I2]).
"""

from tail_recursive import tail_recursive


@tail_recursive
def factorialRR(n, acc=1):  # Verzija funkcije sa rekurzijom repa
    if n == 0:
        return acc
    return factorialRR.tail_call(n - 1, acc * n)  # tail_call nam omogućava optimizaciju


if __name__ == "__main__":
    print(factorialRR(1000))  # Broj rekurzivnih poziva više nije ograničen
    # očekivano: 402387260077093773543702433923003985719374864... (2568 cifara)
