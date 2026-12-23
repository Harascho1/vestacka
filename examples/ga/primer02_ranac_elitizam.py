"""Računske vežbe GA – Primer 2: ranac, elitizam i rulet selekcija

Jedna generacija genetskog algoritma za problem punjenja ranca, korak po korak,
kao „Primer 4” na slajdovima GA str. 5–11: 7 stvari, ranac lakši od 25 kg,
binarno kodiranje, dobrota F je ukupna vrednost stvari u rancu. Elitizam
prenosi dve najbolje jedinke u novu generaciju (str. 7), roditelji se biraju
ruletom (str. 8), rekombinacija je sa jednom tačkom prelaska i maskom 1111000
(str. 9), a mutacija menja po jedan gen svakog potomka (str. 10). Nova
populacija je na str. 11. Pravila: knowledge/pravila/genetski.md.

Slajdovi ovaj primer rešavaju ručno, bez koda. Parove roditelja i gene koji
mutiraju slajd bira slučajno, pa ih ovde main blok zadaje kao na slajdu, a kod
ponavlja korake i računa F, W, udele ruleta i potomke.
U maski ukrštanja 1 znači gen iz prvog roditelja, a 0 gen iz drugog.

Napomena: str. 6 za jedinku 5 (1100000) piše W = 17, a tačno je 7 + 8 = 15.
Str. 11 za istu jedinku piše W = 15.
Napomena: pita na str. 8 za [4] (12/58 = 20,7%) piše 22%, a za [3]
(9/58 = 15,5%) piše 15%. Razlomci uz pitu su tačni.
"""


def hromozom_iz_teksta(tekst):
    return [int(c) for c in tekst]


def hromozom_u_tekst(hromozom):
    return "".join(str(g) for g in hromozom)


def tezina_i_vrednost(hromozom, tezine, vrednosti):
    tezina = sum(t for t, gen in zip(tezine, hromozom) if gen == 1)
    vrednost = sum(v for v, gen in zip(vrednosti, hromozom) if gen == 1)
    return tezina, vrednost


def fitnes(hromozom, tezine, vrednosti):
    return tezina_i_vrednost(hromozom, tezine, vrednosti)[1]


def elitizam(fitnesi, broj_elitnih):
    poredak = sorted(fitnesi, key=lambda oznaka: fitnesi[oznaka], reverse=True)
    return poredak[:broj_elitnih]


def udeli_ruleta(fitnesi):
    ukupno = sum(fitnesi.values())
    return {oznaka: f / ukupno for oznaka, f in fitnesi.items()}


def ukrstanje_maskom(roditelj1, roditelj2, maska):
    potomak1 = [g1 if m == 1 else g2 for g1, g2, m in zip(roditelj1, roditelj2, maska)]
    potomak2 = [g2 if m == 1 else g1 for g1, g2, m in zip(roditelj1, roditelj2, maska)]
    return potomak1, potomak2


def mutacija_na_pozicijama(hromozom, pozicije):
    return [1 - g if i in pozicije else g for i, g in enumerate(hromozom)]


def populacija_u_tekst(populacija, tezine, vrednosti, kapacitet):
    redovi = list()
    for oznaka, hromozom in populacija.items():
        tezina, vrednost = tezina_i_vrednost(hromozom, tezine, vrednosti)
        stvari = ", ".join(str(i + 1) for i, gen in enumerate(hromozom) if gen == 1)
        red = (f"{oznaka:>3}   {hromozom_u_tekst(hromozom)}   F = {vrednost:<3}"
               f" W = {tezina:<3} {{{stvari}}}")
        if tezina >= kapacitet:
            red = red + "   ne staje u ranac"
        redovi.append(red)
    return "\n".join(redovi)


if __name__ == "__main__":
    vrednosti = [5, 8, 3, 2, 7, 9, 4]
    tezine = [7, 8, 4, 10, 4, 6, 4]
    kapacitet = 25
    populacija = {1: hromozom_iz_teksta("1000010"),
                  2: hromozom_iz_teksta("0010000"),
                  3: hromozom_iz_teksta("0001100"),
                  4: hromozom_iz_teksta("0100001"),
                  5: hromozom_iz_teksta("1100000"),
                  6: hromozom_iz_teksta("0000100")}
    parovi = [(4, 3), (6, 4)]
    maska = hromozom_iz_teksta("1111000")
    mutacije = [[0], [6], [1], [2]]

    print(f"Inicijalna populacija (ranac lakši od {kapacitet} kg)")
    print(populacija_u_tekst(populacija, tezine, vrednosti, kapacitet))

    fitnesi = {oznaka: fitnes(h, tezine, vrednosti) for oznaka, h in populacija.items()}
    elitni = elitizam(fitnesi, 2)
    print()
    print("Elitizam:", ", ".join(f"[{oznaka}]" for oznaka in elitni))

    print()
    print("Rulet selekcija")
    ukupno = sum(fitnesi.values())
    for oznaka, udeo in udeli_ruleta(fitnesi).items():
        print(f"[{oznaka}]: {fitnesi[oznaka]}/{ukupno} = {udeo:.1%}")

    print()
    print("Rekombinacija sa jednom tačkom prelaska, maska", hromozom_u_tekst(maska))
    potomci = list()
    for prvi, drugi in parovi:
        potomak1, potomak2 = ukrstanje_maskom(populacija[prvi], populacija[drugi], maska)
        print(f"Za [{prvi}] i [{drugi}]: {hromozom_u_tekst(populacija[prvi])} i"
              f" {hromozom_u_tekst(populacija[drugi])} -> {hromozom_u_tekst(potomak1)} i"
              f" {hromozom_u_tekst(potomak2)}")
        potomci.append(potomak1)
        potomci.append(potomak2)

    print()
    print(f"Mutacija (verovatnoća 1/{len(maska)})")
    mutirani = list()
    for potomak, pozicije in zip(potomci, mutacije):
        mutiran = mutacija_na_pozicijama(potomak, pozicije)
        print(f"{hromozom_u_tekst(potomak)} -> {hromozom_u_tekst(mutiran)}")
        mutirani.append(mutiran)

    nova = {oznaka: populacija[oznaka] for oznaka in sorted(elitni)}
    for i, hromozom in enumerate(mutirani):
        nova[len(populacija) + 1 + i] = hromozom
    print()
    print("Nova populacija")
    print(populacija_u_tekst(nova, tezine, vrednosti, kapacitet))
