"""Računske vežbe GA – Primer 3: ranac, rangiranje i dve tačke prelaska

Jedna generacija genetskog algoritma za problem punjenja ranca, korak po korak,
kao „Primer 2” na slajdovima GA str. 23–28: iste stvari kao u primeru 2, ranac
lakši od 23 kg, 4 jedinke. Roditelji se biraju rangiranjem (str. 25):
jedinke se poređaju po dobroti i dobiju rangove 1–4, a udeo u ruletu je
rang / zbir rangova. Rekombinacija je sa dve tačke prelaska (str. 26), mutacija
menja po jedan gen svakog potomka (str. 27), a potomci zamenjuju sve roditelje
(str. 28). Pravila: knowledge/pravila/genetski.md.

Slajdovi ovaj primer rešavaju ručno, bez koda. Parove roditelja i gene koji
mutiraju slajd bira slučajno, pa ih ovde main blok zadaje kao na slajdu, a kod
ponavlja korake i računa F, W, rangove i potomke.

Napomena: u maski na str. 26 (0011100) jedinica znači gen iz drugog roditelja:
prvi potomak ima krajeve prvog roditelja. Na str. 9 je obrnuto. Ovde 1 uvek
znači gen iz prvog roditelja, pa je maska 1100011. Potomci su isti i istim
redom kao na slajdu.
Napomena: str. 26 drugi par naziva „[4] i [3]”, a na slici je [3] prvi. Ovde
je par (3, 4), kao na slici, da potomci budu istim redom kao na str. 27.
Napomena: drugi potomak drugog para je 0101101 (krajevi 01 i 01 iz [4],
sredina 011 iz [3]), a str. 26 piše 0100101, kao drugi potomak prvog para.
Zato se razlikuje i jedinka 8 u novoj populaciji: mutacija petog gena daje
0101001 (F = 14, W = 22), a str. 28 piše 0100001 (F = 12, W = 12). Ostale
jedinke su kao na slajdu.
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


def rangiranje(fitnesi):
    poredak = sorted(fitnesi, key=lambda oznaka: fitnesi[oznaka])
    return {oznaka: rang for rang, oznaka in enumerate(poredak, 1)}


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


def rangovi_u_tekst(fitnesi, rangovi):
    redovi = list()
    redovi.append("Oznaka  Fitness  Rang")
    for oznaka in sorted(rangovi, key=lambda x: rangovi[x]):
        redovi.append(f"{oznaka:<7} {fitnesi[oznaka]:<8} {rangovi[oznaka]}")
    return "\n".join(redovi)


if __name__ == "__main__":
    vrednosti = [5, 8, 3, 2, 7, 9, 4]
    tezine = [7, 8, 4, 10, 4, 6, 4]
    kapacitet = 23
    populacija = {1: hromozom_iz_teksta("1100100"),
                  2: hromozom_iz_teksta("0010000"),
                  3: hromozom_iz_teksta("0001100"),
                  4: hromozom_iz_teksta("0100001")}
    parovi = [(1, 4), (3, 4)]
    maska = hromozom_iz_teksta("1100011")
    mutacije = [[1], [5], [2], [4]]

    print(f"Inicijalna populacija (ranac lakši od {kapacitet} kg)")
    print(populacija_u_tekst(populacija, tezine, vrednosti, kapacitet))

    fitnesi = {oznaka: fitnes(h, tezine, vrednosti) for oznaka, h in populacija.items()}
    rangovi = rangiranje(fitnesi)
    print()
    print("Rangiranje")
    print(rangovi_u_tekst(fitnesi, rangovi))
    ukupno = sum(rangovi.values())
    for oznaka, udeo in sorted(udeli_ruleta(rangovi).items()):
        print(f"[{oznaka}]: {rangovi[oznaka]}/{ukupno} = {udeo:.0%}")

    print()
    print("Rekombinacija sa dve tačke prelaska, maska", hromozom_u_tekst(maska))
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

    nova = dict()
    for i, hromozom in enumerate(mutirani):
        nova[len(populacija) + 1 + i] = hromozom
    print()
    print("Nova populacija (zamena svih roditelja)")
    print(populacija_u_tekst(nova, tezine, vrednosti, kapacitet))
