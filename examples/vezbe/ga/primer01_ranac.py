"""Računske vežbe GA – Primer 1: problem punjenja ranca

Genetski algoritam bira predmete za ranac nosivosti 25 kg tako da ukupna
vrednost bude što veća. Kodiranje je binarno: gen i je 1 ako je predmet i u
rancu (GA str. 4). Izbor roditelja je rulet selekcija, zamena populacije
elitizam, rekombinacija sa jednom tačkom prelaska (90%), a mutacija menja
svaki gen sa verovatnoćom 1/N (GA str. 5). Kod je sa slajdova GA str. 12–20,
a rezultat sa str. 21. Pravila: knowledge/pravila/genetski.md.

Napomena: slajd 18 piše „potomak1 = mutacija(p1),”. Zarez na kraju pravi tuple
od jednog elementa, pa bi potomak1 bio (lista,) umesto liste. Ovde je zarez
uklonjen.
Napomena: parametri i podaci su konstante modula, kao na slajdu 12, a slajd
20 menja stanje generatora slučajnih brojeva (random.seed). U rešenjima lab 6
parametri i podaci idu kroz argumente [F1], a seed je argument funkcije.
Napomena: slajd 22 ispisuje najbolji i prosečan fitnes na svakih 20
generacija, ali kod sa slajda 20 to ne radi. Ovde je kod kao na slajdu, pa
main blok ispisuje samo rezultat, kao slajd 21.
"""

import random

PREDMETI = [
    ("mapa", 1, 15),
    ("kompas", 1, 20),
    ("voda", 6, 90),
    ("sendvič", 2, 40),
    ("čokolada", 1, 10),
    ("konzerva", 3, 35),
    ("banana", 1, 12),
    ("jabuka", 1, 10),
    ("sir", 2, 30),
    ("sok", 4, 10),
    ("krema za sunčanje", 1, 25),
    ("fotoaparat", 3, 30),
    ("majica", 1, 15),
    ("pantalone", 2, 10),
    ("kabanica", 2, 70),
    ("vodootporne pantalone", 4, 75),
    ("jakna", 5, 80),
    ("šator", 9, 100),
    ("vreća za spavanje", 4, 60),
    ("knjiga", 3, 10),
    ("baterijska lampa", 1, 35),
    ("šolja", 1, 30)]

KAPACITET = 25    # nosivost ranca u kg

TEZINE = [p[1] for p in PREDMETI]
VREDNOSTI = [p[2] for p in PREDMETI]
N = len(PREDMETI)

VELICINA_POPULACIJE = 100
BROJ_GENERACIJA = 200
VEROVATNOCA_UKRSTANJA = 0.9
VEROVATNOCA_MUTACIJE = 1 / N
BROJ_ELITNIH = 2
SEED = 42

# Koeficijent kazne: za svaki kilogram viška oduzimamo
# dvostruko više nego što vredi "najisplativiji" kilogram.
KOEF_KAZNE = 2 * max(v / t for t, v in zip(TEZINE, VREDNOSTI))


def tezina_i_vrednost(hromozom):
    tezina = sum(t for t, gen in zip(TEZINE, hromozom) if gen == 1)
    vrednost = sum(v for v, gen in zip(VREDNOSTI, hromozom) if gen == 1)
    return tezina, vrednost


def fitnes(hromozom):
    tezina, vrednost = tezina_i_vrednost(hromozom)
    if tezina <= KAPACITET:
        return vrednost
    visak = tezina - KAPACITET
    return max(0.0, vrednost - KOEF_KAZNE * visak)


def slucajna_jedinka():
    return [random.randint(0, 1) for _ in range(N)]


def pocetna_populacija(velicina):
    return [slucajna_jedinka() for _ in range(velicina)]


def najbolje_dopustivo(populacija):
    trenutno_resenje, trenutna_vrednost = None, -1
    for h in populacija:
        tezina, vrednost = tezina_i_vrednost(h)
        if tezina <= KAPACITET and vrednost > trenutna_vrednost:
            trenutno_resenje, trenutna_vrednost = h[:], vrednost
    return trenutno_resenje, trenutna_vrednost


def rulet_selekcija(populacija, fitnesi):
    ukupno = sum(fitnesi)
    if ukupno == 0:
        return random.choice(populacija)

    r = random.uniform(0, ukupno)
    zbir = 0.0
    for jedinka, f in zip(populacija, fitnesi):
        zbir += f
        if zbir >= r:
            return jedinka
    return populacija[-1]


def ukrstanje_jedna_tacka(roditelj1, roditelj2):
    tacka = random.randint(1, N - 1)
    potomak1 = roditelj1[:tacka] + roditelj2[tacka:]
    potomak2 = roditelj2[:tacka] + roditelj1[tacka:]
    return potomak1, potomak2


def mutacija(hromozom):
    return [1 - g if random.random() < VEROVATNOCA_MUTACIJE else g for g in hromozom]


def elitizam(populacija, fitnesi):
    poredak = sorted(range(len(populacija)), key=lambda i: fitnesi[i], reverse=True)
    return [populacija[i][:] for i in poredak[:BROJ_ELITNIH]]


def kreiranje_potomaka(populacija, fitnesi):
    r1 = rulet_selekcija(populacija, fitnesi)
    r2 = rulet_selekcija(populacija, fitnesi)

    if random.random() < VEROVATNOCA_UKRSTANJA:
        p1, p2 = ukrstanje_jedna_tacka(r1, r2)
    else:
        p1, p2 = r1[:], r2[:]
    potomak1 = mutacija(p1)
    potomak2 = mutacija(p2)

    return potomak1, potomak2


def nova_generacija(populacija, fitnesi):
    nova = elitizam(populacija, fitnesi)
    while len(nova) < len(populacija):
        for potomak in kreiranje_potomaka(populacija, fitnesi):
            if len(nova) < len(populacija):
                nova.append(potomak)
    return nova


def genetski_algoritam():
    if SEED is not None:
        random.seed(SEED)
    populacija = pocetna_populacija(VELICINA_POPULACIJE)
    najbolje_resenje, najbolja_vrednost = None, -1

    for generacija in range(BROJ_GENERACIJA):
        fitnesi = [fitnes(h) for h in populacija]
        populacija = nova_generacija(populacija, fitnesi)
    najbolje_resenje, najbolja_vrednost = najbolje_dopustivo(populacija)

    return najbolje_resenje, najbolja_vrednost


if __name__ == "__main__":
    resenje, vrednost = genetski_algoritam()
    print("Hromozom:", "".join(str(g) for g in resenje))
    print("Predmeti u rancu:")
    for (ime, tezina, cena), gen in zip(PREDMETI, resenje):
        if gen == 1:
            print(f" - {ime:<23} težina {tezina} kg, vrednost {cena}")
    print(f"Ukupna težina: {tezina_i_vrednost(resenje)[0]}/{KAPACITET} kg")
    print("Ukupna vrednost:", vrednost)
