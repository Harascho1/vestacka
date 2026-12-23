"""Lab vežba 6 – Zadatak 6: minimum funkcije R(x, y)

Genetskim algoritmom se traži minimum funkcije
R(x, y) = 20 + x² + y² - 10·(cos 2πx + cos 2πy) na intervalu
x, y ∈ [-5.12, 5.12]. Globalni minimum je R(0, 0) = 0, a funkcija ima veliki
broj lokalnih minimuma.

Genetski algoritam sa vežbi (GA str. 12–20), sa koracima iz teksta vežbe:
početna populacija (pocetna_populacija), dobrota (fitnes), izbor roditelja
(rangiranje i rulet_selekcija), rekombinacija (ukrstanje_dve_tacke), mutacija
(mutacija), zamena populacije (nova_generacija) i uslov za kraj (broj
generacija).
Kodiranje: binarno; svaka promenljiva ima 16 bita (N = 32), prvih 16 gena je
x, a drugih 16 y. Vrednost se dobija dekodiranjem (dekodiranje):
x = -5.12 + k · 10.24 / (2^16 - 1), gde je k ceo broj čiji je binarni zapis
odgovarajućih 16 gena.
Dobrota: f = 1 / (1 + R(x, y)).
Izbor roditelja: rangiranje (GA str. 25, EVO str. 34). Jedinke se sortiraju po
dobroti i dobijaju rangove 1..n, gde najlošija ima rang 1. Roditelj se bira
ruletom nad rangovima umesto nad dobrotama.
Zamena populacije: elitizam, E = 2 (GA str. 17, EVO str. 37). Dve najbolje
jedinke prelaze u novu generaciju, a ostatak čine potomci.
Rekombinacija: pr = 85%, dve tačke prelaska (GA str. 26, EVO str. 42–43):
potomak uzima sredinu, od prve do druge tačke, iz drugog roditelja, a ostale
gene iz prvog.
Mutacija: svaki bit se invertuje sa verovatnoćom 1/N, kao na vežbama (GA str.
16).
Parametri: n = 100, 300 generacija.

Napomena: sa 16 bita k ide od 0 do 65535, pa x = 0 nije u skupu vrednosti
(dobio bi se za k = 32767.5). Najbliže vrednosti su k = 32767 i k = 32768, sa
x ≈ ∓0.000078, pa je najmanje R koje kodiranje može da da oko 0.0000024, a ne
tačno 0.
"""

import math
import random


def dekodiranje(geni, donja, gornja):
    k = sum(g * 2 ** i for i, g in enumerate(reversed(geni)))
    return donja + k * (gornja - donja) / (2 ** len(geni) - 1)


def promenljive(hromozom, donja, gornja):
    polovina = len(hromozom) // 2
    return (dekodiranje(hromozom[:polovina], donja, gornja),
            dekodiranje(hromozom[polovina:], donja, gornja))


def funkcija_r(x, y):
    return 20 + x ** 2 + y ** 2 - 10 * (math.cos(2 * math.pi * x) + math.cos(2 * math.pi * y))


def fitnes(hromozom, donja, gornja):
    x, y = promenljive(hromozom, donja, gornja)
    return 1 / (1 + funkcija_r(x, y))


def slucajna_jedinka(broj_gena):
    return [random.randint(0, 1) for _ in range(broj_gena)]


def pocetna_populacija(velicina, broj_gena):
    return [slucajna_jedinka(broj_gena) for _ in range(velicina)]


def rangiranje(fitnesi):
    poredak = sorted(range(len(fitnesi)), key=lambda i: fitnesi[i])
    rangovi = {i: rang for rang, i in enumerate(poredak, 1)}
    return [rangovi[i] for i in range(len(fitnesi))]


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


def ukrstanje_dve_tacke(roditelj1, roditelj2):
    prva, druga = sorted(random.sample(range(1, len(roditelj1)), 2))
    potomak1 = roditelj1[:prva] + roditelj2[prva:druga] + roditelj1[druga:]
    potomak2 = roditelj2[:prva] + roditelj1[prva:druga] + roditelj2[druga:]
    return potomak1, potomak2


def mutacija(hromozom, verovatnoca_mutacije):
    return [1 - g if random.random() < verovatnoca_mutacije else g for g in hromozom]


def elitizam(populacija, fitnesi, broj_elitnih):
    poredak = sorted(range(len(populacija)), key=lambda i: fitnesi[i], reverse=True)
    return [populacija[i][:] for i in poredak[:broj_elitnih]]


def kreiranje_potomaka(populacija, rangovi, verovatnoca_ukrstanja, verovatnoca_mutacije):
    # rulet nad rangovima umesto nad dobrotama (EVO str. 34)
    r1 = rulet_selekcija(populacija, rangovi)
    r2 = rulet_selekcija(populacija, rangovi)

    if random.random() < verovatnoca_ukrstanja:
        p1, p2 = ukrstanje_dve_tacke(r1, r2)
    else:
        p1, p2 = r1[:], r2[:]
    potomak1 = mutacija(p1, verovatnoca_mutacije)
    potomak2 = mutacija(p2, verovatnoca_mutacije)

    return potomak1, potomak2


def nova_generacija(populacija, fitnesi, broj_elitnih, verovatnoca_ukrstanja,
                    verovatnoca_mutacije):
    nova = elitizam(populacija, fitnesi, broj_elitnih)
    rangovi = rangiranje(fitnesi)
    while len(nova) < len(populacija):
        for potomak in kreiranje_potomaka(populacija, rangovi,
                                          verovatnoca_ukrstanja, verovatnoca_mutacije):
            if len(nova) < len(populacija):
                nova.append(potomak)
    return nova


def minimum_funkcije(seed, donja=-5.12, gornja=5.12, broj_bita=16, velicina_populacije=100,
                     broj_generacija=300, verovatnoca_ukrstanja=0.85, broj_elitnih=2):
    random.seed(seed)
    broj_gena = 2 * broj_bita
    verovatnoca_mutacije = 1 / broj_gena
    populacija = pocetna_populacija(velicina_populacije, broj_gena)
    najbolje_resenje, najbolji_fitnes = None, -1
    istorija = list()

    for generacija in range(broj_generacija):
        fitnesi = [fitnes(h, donja, gornja) for h in populacija]
        najbolji = max(range(len(populacija)), key=lambda i: fitnesi[i])
        if fitnesi[najbolji] > najbolji_fitnes:
            najbolje_resenje, najbolji_fitnes = populacija[najbolji][:], fitnesi[najbolji]
        istorija.append((generacija, fitnesi[najbolji], sum(fitnesi) / len(fitnesi)))
        populacija = nova_generacija(populacija, fitnesi, broj_elitnih,
                                     verovatnoca_ukrstanja, verovatnoca_mutacije)

    return najbolje_resenje, najbolji_fitnes, istorija


def istorija_u_tekst(istorija, korak=20):
    redovi = list()
    for generacija, najbolja, prosecna in istorija:
        if generacija % korak == 0 or generacija == len(istorija) - 1:
            redovi.append(f"Generacija {generacija:3} | najbolja dobrota: {najbolja:.6g}"
                          f" | prosečna dobrota: {prosecna:.6g}")
    return "\n".join(redovi)


if __name__ == "__main__":
    vrednosti_r = list()
    for seed in range(1, 11):
        resenje, dobrota, istorija = minimum_funkcije(seed)
        x, y = promenljive(resenje, -5.12, 5.12)
        r = funkcija_r(x, y)
        vrednosti_r.append(r)
        print(f"Pokretanje {seed} (seed = {seed})")
        print(istorija_u_tekst(istorija))
        print("Hromozom:", "".join(str(g) for g in resenje))
        print(f"x = {x:.6f}, y = {y:.6f}, R(x, y) = {r:.6g}, dobrota: {dobrota:.6g}")
        print()
    print(f"Najmanje R(x, y) u 10 pokretanja: {min(vrednosti_r):.6g}"
          f" (pokretanje {vrednosti_r.index(min(vrednosti_r)) + 1})")
    print(f"Prosečno R(x, y): {sum(vrednosti_r) / len(vrednosti_r):.6g}")
