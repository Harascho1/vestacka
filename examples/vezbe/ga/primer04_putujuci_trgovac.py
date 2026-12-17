"""Računske vežbe GA – Primer 4: putujući trgovac, permutaciono kodiranje

Jedna generacija genetskog algoritma za problem putujućeg trgovca, korak po
korak, kao na slajdovima GA str. 29–35: graf sa 5 gradova (str. 31),
permutaciono kodiranje, hromozom je redosled obilaska gradova (str. 30).
D je dužina puta, a dobrota je F = 1 / D. Roditelji se biraju ruletom (str.
32), rekombinacija je sa jednom tačkom prelaska i maskom 11100 (str. 33):
potomak uzima gradove prvog roditelja do tačke, a ostale redom kojim su u
drugom roditelju. Mutacija zamenjuje mesta dva gena (str. 34), a nova
populacija je na str. 35. Pravila: knowledge/pravila/genetski.md.

Slajdovi ovaj primer rešavaju ručno, bez koda. Parove roditelja i gene koji
menjaju mesta slajd bira slučajno, pa ih ovde main blok zadaje kao na slajdu,
a kod ponavlja korake i računa D, F, udele ruleta i potomke. Graf je u
formatu {grad: [(sused, rastojanje)]}, kao graf sa cenama u AT2, bez
heuristike.

Napomena: slajdovi računaju D kao dužinu puta bez povratka u prvi grad:
14325 ima D = 15 + 5 + 7 + 4 = 31, kao na str. 32. Tako radi i ovaj kod.
Napomena: slajdovi ne kažu kako se F računa iz D. F na str. 32 (4, 7, 2, 5)
ne sledi iz D: put sa D = 32 ima veće F od puta sa D = 31. F na str. 35
(3, 2, 2.9, 2.5) je približno 75 / D. Ovde je F = 1 / D, kao u lab 6.
"""


def hromozom_iz_teksta(tekst):
    return [int(c) for c in tekst]


def hromozom_u_tekst(hromozom):
    return "".join(str(g) for g in hromozom)


def duzina_puta(hromozom, graf):
    return sum(dict(graf[a])[b] for a, b in zip(hromozom, hromozom[1:]))


def fitnes(hromozom, graf):
    return 1 / duzina_puta(hromozom, graf)


def udeli_ruleta(fitnesi):
    ukupno = sum(fitnesi.values())
    return {oznaka: f / ukupno for oznaka, f in fitnesi.items()}


def dopuna(roditelj1, roditelj2, maska):
    zadrzani = [g for g, m in zip(roditelj1, maska) if m == 1]
    ostali = iter([g for g in roditelj2 if g not in zadrzani])
    return [g if m == 1 else next(ostali) for g, m in zip(roditelj1, maska)]


def ukrstanje_permutacija(roditelj1, roditelj2, maska):
    return dopuna(roditelj1, roditelj2, maska), dopuna(roditelj2, roditelj1, maska)


def zamena_gena(hromozom, i, j):
    potomak = hromozom[:]
    potomak[i], potomak[j] = potomak[j], potomak[i]
    return potomak


def populacija_u_tekst(populacija, graf):
    redovi = list()
    for oznaka, hromozom in populacija.items():
        duzina = duzina_puta(hromozom, graf)
        redovi.append(f"{oznaka:>3}   {hromozom_u_tekst(hromozom)}   D = {duzina:<3}"
                      f" F = 1/{duzina} = {fitnes(hromozom, graf):.4f}")
    return "\n".join(redovi)


if __name__ == "__main__":
    graf = {1: [(2, 2), (3, 3), (4, 15), (5, 4)],
            2: [(1, 2), (3, 7), (4, 6), (5, 4)],
            3: [(1, 3), (2, 7), (4, 5), (5, 10)],
            4: [(1, 15), (2, 6), (3, 5), (5, 5)],
            5: [(1, 4), (2, 4), (3, 10), (4, 5)]}
    populacija = {1: hromozom_iz_teksta("14325"),
                  2: hromozom_iz_teksta("43125"),
                  3: hromozom_iz_teksta("53241"),
                  4: hromozom_iz_teksta("21453")}
    parovi = [(1, 3), (2, 4)]
    maska = hromozom_iz_teksta("11100")
    zamene = [(1, 3), (0, 2), (0, 1), (0, 4)]

    print("Inicijalna populacija")
    print(populacija_u_tekst(populacija, graf))

    fitnesi = {oznaka: fitnes(h, graf) for oznaka, h in populacija.items()}
    print()
    print("Rulet selekcija")
    for oznaka, udeo in udeli_ruleta(fitnesi).items():
        print(f"[{oznaka}]: {udeo:.1%}")

    print()
    print("Rekombinacija sa jednom tačkom prelaska, maska", hromozom_u_tekst(maska))
    potomci = list()
    for prvi, drugi in parovi:
        potomak1, potomak2 = ukrstanje_permutacija(populacija[prvi], populacija[drugi], maska)
        print(f"Za [{prvi}] i [{drugi}]: {hromozom_u_tekst(populacija[prvi])} i"
              f" {hromozom_u_tekst(populacija[drugi])} -> {hromozom_u_tekst(potomak1)} i"
              f" {hromozom_u_tekst(potomak2)}")
        potomci.append(potomak1)
        potomci.append(potomak2)

    print()
    print("Mutacija (zamena mesta dva gena)")
    mutirani = list()
    for potomak, (i, j) in zip(potomci, zamene):
        mutiran = zamena_gena(potomak, i, j)
        print(f"{hromozom_u_tekst(potomak)} -> {hromozom_u_tekst(mutiran)}")
        mutirani.append(mutiran)

    nova = dict()
    for i, hromozom in enumerate(mutirani):
        nova[len(populacija) + 1 + i] = hromozom
    print()
    print("Nova populacija")
    print(populacija_u_tekst(nova, graf))
