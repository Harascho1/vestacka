"""Računske vežbe PY2 – Primer 7: kompozicija funkcija

compose prima niz funkcija i vraća jednu funkciju koja ih primenjuje redom,
s leva na desno (PY2 str. 37–38). head je prva funkcija, a tail ostale. Dok
ima bar dve u tail, compose se poziva rekurzivno nad tail.

compose(add, multiply, add, subtract, divide)(10) računa
((((10 + 10) * 10) + 10) - 2) // 2 = 104, isto kao combination napisan ručno
ugnježdenim pozivima.

Napomena: add, subtract, multiply, divide i combination su lambda izrazi
dodeljeni imenima na nivou modula, kao na slajdu. U rešenjima se funkcija piše
sa def.
"""

add = lambda x: x + 10
subtract = lambda x: x - 2
multiply = lambda x: x * 10
divide = lambda x: x // 2


def compose(*funcs):
    head, *tail = funcs
    if (len(tail) >= 2):
        return lambda x: compose(*tail)(head(x))
    else:
        [first] = tail
        return lambda x: first(head(x))


combination = lambda x: divide(subtract(add(multiply(add(x)))))


if __name__ == "__main__":
    print(compose(add, multiply, add, subtract, divide)(10))
    # očekivano: 104
    print(combination(10))  # Kombinacija korišćenjem lambda izraza
    # očekivano: 104
