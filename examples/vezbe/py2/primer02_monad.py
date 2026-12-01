"""Računske vežbe PY2 – Primer 2: monad

Kako funkcija ostaje čista, a ipak „javlja” šta je radila (PY2 str. 9–13):
- kvadrat je čista funkcija;
- kvadratP štampa, pa ima I/O posledicu i više nije čista (str. 9);
- kvadratPP umesto štampe vraća par (rezultat, opis), ali se više ne može
  ulančati, jer vraća par, a prima broj (str. 10);
- kombinacijaFunkcija ulančava tačno dve funkcije (str. 11);
- unit pretvara broj u par, a bind primenjuje funkciju na par i nadovezuje
  opis, pa se ulančava proizvoljno mnogo poziva (str. 12–13).

Napomena: kvadratP namerno ima print, da pokaže posledicu ([F3]). Anotacije
tipova sa slajda (x: int, -> (int, str)) su izostavljene (opste.md). Imena su
sa slajda, pa ostaju u camelCase.

Pravila: knowledge/pravila/funkcionalni_stil.md
"""


def kvadrat(x):
    return x ** 2


def kvadratP(x):
    print("Broj za kvadriranje je " + str(x))  # I/O posledica
    return x ** 2


def kvadratPP(x):
    broj = "Broj: " + str(x)
    return (x ** 2, broj)


def kombinacijaFunkcija(drugaFja, prvaFja, broj):
    prviRez = prvaFja(broj)
    drugiRez = drugaFja(prviRez[0])
    return (drugiRez[0], prviRez[1] + ", " + drugiRez[1])


def bind(fja, prethodni):
    rez = fja(prethodni[0])
    return (rez[0], prethodni[1] +
            (", " if prethodni[1] else "") +
            rez[1])


def unit(broj):
    return (broj, "")


if __name__ == "__main__":
    print(kvadrat(3))
    # očekivano: 9
    print(kvadratP(3))
    # očekivano: Broj za kvadriranje je 3, pa 9
    print(kvadratPP(3))
    # očekivano: (9, 'Broj: 3')
    print(kombinacijaFunkcija(kvadratPP, kvadratPP, 2))
    # očekivano: (16, 'Broj: 2, Broj: 4')
    print(bind(kvadratPP,
               (bind(kvadratPP,
                     (bind(kvadratPP,
                           unit(2)))))))
    # očekivano: (256, 'Broj: 2, Broj: 4, Broj: 16')
