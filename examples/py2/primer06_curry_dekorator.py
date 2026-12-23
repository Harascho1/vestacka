"""Računske vežbe PY2 – Primer 6: opšta curry funkcija i dekorator

curry radi za funkciju sa bilo kojim brojem parametara (PY2 str. 33–36). Broj
parametara čita iz func.__code__.co_argcount:
- kad ima više argumenata nego parametara, vraća None;
- kad ih ima tačno koliko treba, poziva funkciju;
- kad ih ima manje, vraća lambda izraz koji čeka ostale argumente i zove curry
  ponovo sa svim dosadašnjim.

@curry iznad add „pakuje” add u curry, pa add(10)(20)(30) i add(10, 20)(30)
daju 60, a add(10) i add(10, 20) vraćaju funkciju koja čeka ostatak. Posle tri
argumenta rezultat je broj, pa add(10)(20)(30)(40) baca TypeError (str. 36).
"""


def curry(func, *args, **kwargs):
    if (len(args) + len(kwargs)) > func.__code__.co_argcount:
        return None
    if (len(args) + len(kwargs)) == func.__code__.co_argcount:
        return func(*args, **kwargs)
    return (lambda *x, **y: curry(func, *(args + x), **dict(kwargs, **y)))


@curry  # Dekorator koji "pakuje" funkciju u poziv curry funkcije
def add(x, y, z):
    return x + y + z


if __name__ == "__main__":
    curryVerzija = curry(add)
    print(add(10)(20)(30))
    # očekivano: 60
    print(curryVerzija(10)(20)(30))
    # očekivano: 60
    print(add(10, 20)(30))
    # očekivano: 60
    print(add(10))
    # očekivano: <function curry.<locals>.<lambda> at 0x...>
