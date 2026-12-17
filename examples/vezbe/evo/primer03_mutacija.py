"""Predavanje EVO – Primer 3: mutacija

Primeri mutacije sa predavanja „Evolucioni pristupi: genetski algoritmi”.
Binarno kodiranje: invertuju se slučajno izabrani bitovi (str. 51 i 52).
Permutaciono kodiranje: zamenjuju se mesta slučajno izabranih gena, pa
hromozom ostaje permutacija (str. 53). Kodiranje vrednostima: pojedinim
genima se doda mala vrednost (str. 54). Pravila: knowledge/pravila/genetski.md.

Predavanje nema kod, pa je kod naš. Gene koji mutiraju slajd bira slučajno,
pa ih ovde main blok zadaje kao na slajdu. Pozicije se broje od 0.
"""


def hromozom_iz_teksta(tekst):
    return [int(c) for c in tekst]


def hromozom_u_tekst(hromozom):
    return "".join(str(g) for g in hromozom)


def mutacija_na_pozicijama(hromozom, pozicije):
    return [1 - g if i in pozicije else g for i, g in enumerate(hromozom)]


def zamena_gena(hromozom, i, j):
    potomak = hromozom[:]
    potomak[i], potomak[j] = potomak[j], potomak[i]
    return potomak


def mutacija_vrednosti(hromozom, promene):
    return [g + promene.get(i, 0) for i, g in enumerate(hromozom)]


def vrednosti_u_tekst(hromozom):
    return " ".join(f"{g:5.1f}" for g in hromozom)


if __name__ == "__main__":
    print("Binarno kodiranje (str. 51)")
    p = hromozom_iz_teksta("0100100110110101")
    print("  P: ", hromozom_u_tekst(p))
    print("  Pm:", hromozom_u_tekst(mutacija_na_pozicijama(p, [3, 7, 8, 15])))

    print("Binarno kodiranje (str. 52)")
    p = hromozom_iz_teksta("11101001000")
    print("  P: ", hromozom_u_tekst(p))
    print("  Pm:", hromozom_u_tekst(mutacija_na_pozicijama(p, [6])))

    print("Permutaciono kodiranje, zamena gena 2 i 7 (str. 53)")
    p = hromozom_iz_teksta("168235479")
    print("  P: ", " ".join(str(g) for g in p))
    print("  Pm:", " ".join(str(g) for g in zamena_gena(p, 3, 7)))

    print("Kodiranje vrednostima, +0,6 i -0,2 (str. 54)")
    p = [-3.6, -1.5, 9.8, 5.2, -2.5]
    print("  P: ", vrednosti_u_tekst(p))
    print("  Pm:", vrednosti_u_tekst(mutacija_vrednosti(p, {1: 0.6, 4: -0.2})))
