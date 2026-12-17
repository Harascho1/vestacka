"""Predavanje EVO – Primer 1: rulet selekcija

Rulet selekcija sa predavanja „Evolucioni pristupi: genetski algoritmi”,
str. 35: jedinke A, B i C imaju dobrote 3, 1 i 2, pa dobijaju 3/6 = 50%,
1/6 = 17% i 2/6 = 33% točka. Točak se zavrti n puta za izbor n jedinki.
Pravila: knowledge/pravila/genetski.md.

Predavanje nema kod, pa je kod naš. Izbor jedinke je petlja iz
rulet_selekcija sa slajdova GA (str. 15), ali broj r dobija kao argument,
umesto random.uniform(0, ukupno), da bi primer uvek dao isti rezultat. Main
blok bira r iz svakog dela točka.
"""

from itertools import accumulate


def udeli_ruleta(fitnesi):
    ukupno = sum(fitnesi.values())
    return {oznaka: f / ukupno for oznaka, f in fitnesi.items()}


def delovi_tocka(fitnesi):
    granice = list(accumulate(fitnesi.values()))
    pocetci = [0] + granice[:-1]
    return {oznaka: (pocetak, granica)
            for oznaka, pocetak, granica in zip(fitnesi, pocetci, granice)}


def izbor_ruletom(fitnesi, r):
    zbir = 0.0
    for jedinka, f in fitnesi.items():
        zbir += f
        if zbir >= r:
            return jedinka
    return list(fitnesi)[-1]


if __name__ == "__main__":
    fitnesi = {"A": 3, "B": 1, "C": 2}
    ukupno = sum(fitnesi.values())
    udeli = udeli_ruleta(fitnesi)
    for oznaka, (pocetak, granica) in delovi_tocka(fitnesi).items():
        print(f"fitness({oznaka}) = {fitnesi[oznaka]}: {fitnesi[oznaka]}/{ukupno}"
              f" = {udeli[oznaka]:.0%}, deo točka ({pocetak}, {granica}]")
    for r in [1.5, 3.5, 5.0]:
        print(f"r = {r}: izabrana je jedinka {izbor_ruletom(fitnesi, r)}")
