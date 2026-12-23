"""Računske vežbe PY2 – Primer 5: curry i uncurry

Currying pretvara funkciju sa više argumenata u niz poziva funkcija sa po
jednim argumentom (PY2 str. 29–30):
- curry je lanac lambda izraza, pa curry(1)(2)(3) poziva dodaj(1, 2, 3);
- g, h i i rade isto preko ugnježdenih funkcija;
- uncurry je obrnuto: prima sve argumente odjednom i poziva curry.

Napomena: na slajdu g poziva f, uz komentar „f je u našem primeru add”. Ovde
g poziva dodaj, da bi primer mogao da se pokrene.

Napomena: curry i uncurry su lambda izrazi dodeljeni imenima na nivou modula,
kao na slajdu. U rešenjima se funkcija piše sa def.
"""


def dodaj(a, b, c):
    return a + b + c


curry = lambda a: lambda b: lambda c: dodaj(a, b, c)


def g(x):
    def h(y):
        def i(z):
            return dodaj(x, y, z)
        return i
    return h


uncurry = lambda x, y, z: curry(x)(y)(z)


if __name__ == "__main__":
    print(curry(1)(2)(3))
    # očekivano: 6
    print(g(1)(2)(3))
    # očekivano: 6
    print(uncurry(1, 2, 3))
    # očekivano: 6
