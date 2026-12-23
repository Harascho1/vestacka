"""Lab vežba 6 – Zadatak 7: raspored 20 poslova na 4 mašine

Dvadeset poslova, sa trajanjima iz Tabele 3, raspoređuje se na 4 identične
mašine tako da vreme završetka najopterećenije mašine bude najmanje. Poslovi
se na mašini izvršavaju jedan za drugim, a svaki posao u celosti na jednoj
mašini. Ukupno trajanje svih poslova je 348, pa vreme završetka ne može biti
manje od 87.

Genetski algoritam sa vežbi (GA str. 12–20), sa koracima iz teksta vežbe:
početna populacija (pocetna_populacija), dobrota (fitnes), izbor roditelja
(rulet_selekcija), rekombinacija (ukrstanje_tri_tacke), mutacija (mutacija),
zamena populacije (nova_generacija) i uslov za kraj (broj generacija).
Kodiranje: celobrojno; i-ti gen ima vrednost 1–4 i predstavlja mašinu na
kojoj se izvršava posao i (N = 20). Posao i je na mestu i - 1 u hromozomu.
Dobrota: f = 1 / Tmax, gde je Tmax najveći zbir trajanja poslova dodeljenih
jednoj mašini (vreme_zavrsetka).
Izbor roditelja: rulet selekcija, kao na vežbama (GA str. 15).
Zamena populacije: zamena cele populacije (GA str. 23). Novu generaciju čine
samo potomci, pa se najbolje rešenje pamti posebno, kroz sve generacije.
Rekombinacija: pr = 80%, tri tačke prelaska. Potomak uzima gene prvog
roditelja do prve tačke i od druge do treće, a ostale iz drugog roditelja,
pa se delovi roditelja smenjuju, kao kod dve tačke (EVO str. 42–43).
Mutacija: svaki gen sa verovatnoćom 1/N dobija drugu, slučajno izabranu
mašinu. Celobrojni gen nema invertovanje kao bit, pa je ovo kodiranje
vrednostima (EVO str. 54): menja se vrednost gena, a nova vrednost je iz
istog domena.
Parametri: n = 100, 300 generacija.
"""

import random


def opterecenja(hromozom, trajanja, masine):
    return {masina: sum(t for t, m in zip(trajanja, hromozom) if m == masina)
            for masina in masine}


def vreme_zavrsetka(hromozom, trajanja, masine):
    return max(opterecenja(hromozom, trajanja, masine).values())


def fitnes(hromozom, trajanja, masine):
    return 1 / vreme_zavrsetka(hromozom, trajanja, masine)


def slucajna_jedinka(broj_gena, vrednosti):
    return [random.choice(vrednosti) for _ in range(broj_gena)]


def pocetna_populacija(velicina, broj_gena, vrednosti):
    return [slucajna_jedinka(broj_gena, vrednosti) for _ in range(velicina)]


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


def ukrstanje_tri_tacke(roditelj1, roditelj2):
    prva, druga, treca = sorted(random.sample(range(1, len(roditelj1)), 3))
    potomak1 = (roditelj1[:prva] + roditelj2[prva:druga]
                + roditelj1[druga:treca] + roditelj2[treca:])
    potomak2 = (roditelj2[:prva] + roditelj1[prva:druga]
                + roditelj2[druga:treca] + roditelj1[treca:])
    return potomak1, potomak2


def mutacija(hromozom, verovatnoca_mutacije, vrednosti):
    return [random.choice([v for v in vrednosti if v != g])
            if random.random() < verovatnoca_mutacije else g for g in hromozom]


def kreiranje_potomaka(populacija, fitnesi, verovatnoca_ukrstanja, verovatnoca_mutacije,
                       vrednosti):
    r1 = rulet_selekcija(populacija, fitnesi)
    r2 = rulet_selekcija(populacija, fitnesi)

    if random.random() < verovatnoca_ukrstanja:
        p1, p2 = ukrstanje_tri_tacke(r1, r2)
    else:
        p1, p2 = r1[:], r2[:]
    potomak1 = mutacija(p1, verovatnoca_mutacije, vrednosti)
    potomak2 = mutacija(p2, verovatnoca_mutacije, vrednosti)

    return potomak1, potomak2


def nova_generacija(populacija, fitnesi, verovatnoca_ukrstanja, verovatnoca_mutacije,
                    vrednosti):
    nova = list()
    while len(nova) < len(populacija):
        for potomak in kreiranje_potomaka(populacija, fitnesi, verovatnoca_ukrstanja,
                                          verovatnoca_mutacije, vrednosti):
            if len(nova) < len(populacija):
                nova.append(potomak)
    return nova


def poslovi_na_masinama(trajanja, seed, masine=(1, 2, 3, 4), velicina_populacije=100,
                        broj_generacija=300, verovatnoca_ukrstanja=0.8):
    random.seed(seed)
    verovatnoca_mutacije = 1 / len(trajanja)
    populacija = pocetna_populacija(velicina_populacije, len(trajanja), masine)
    najbolje_resenje, najbolji_fitnes = None, -1
    istorija = list()

    for generacija in range(broj_generacija):
        fitnesi = [fitnes(h, trajanja, masine) for h in populacija]
        najbolji = max(range(len(populacija)), key=lambda i: fitnesi[i])
        if fitnesi[najbolji] > najbolji_fitnes:
            najbolje_resenje, najbolji_fitnes = populacija[najbolji][:], fitnesi[najbolji]
        istorija.append((generacija, fitnesi[najbolji], sum(fitnesi) / len(fitnesi)))
        populacija = nova_generacija(populacija, fitnesi, verovatnoca_ukrstanja,
                                     verovatnoca_mutacije, masine)

    return najbolje_resenje, najbolji_fitnes, istorija


def istorija_u_tekst(istorija, korak=20):
    redovi = list()
    for generacija, najbolja, prosecna in istorija:
        if generacija % korak == 0 or generacija == len(istorija) - 1:
            redovi.append(f"Generacija {generacija:3} | najbolja dobrota: {najbolja:.6g}"
                          f" | prosečna dobrota: {prosecna:.6g}")
    return "\n".join(redovi)


def raspored_u_tekst(hromozom, trajanja, masine):
    ukupno = opterecenja(hromozom, trajanja, masine)
    redovi = list()
    for masina in masine:
        poslovi = [posao for posao, m in enumerate(hromozom, 1) if m == masina]
        redovi.append(f"Mašina {masina}: poslovi {poslovi}, ukupno trajanje {ukupno[masina]}")
    return "\n".join(redovi)


if __name__ == "__main__":
    trajanja = [13, 22, 21, 8, 15, 23, 19, 24, 22, 6,
                23, 4, 30, 19, 12, 21, 11, 10, 26, 19]
    masine = (1, 2, 3, 4)
    vremena = list()
    for seed in range(1, 11):
        resenje, dobrota, istorija = poslovi_na_masinama(trajanja, seed)
        tmax = vreme_zavrsetka(resenje, trajanja, masine)
        vremena.append(tmax)
        print(f"Pokretanje {seed} (seed = {seed})")
        print(istorija_u_tekst(istorija))
        print(raspored_u_tekst(resenje, trajanja, masine))
        print(f"Dobrota: {dobrota:.6g}, vreme završetka Tmax: {tmax}")
        print()
    print(f"Najmanje vreme završetka u 10 pokretanja: {min(vremena)}"
          f" (pokretanje {vremena.index(min(vremena)) + 1})")
    print(f"Prosečno vreme završetka: {sum(vremena) / len(vremena)}")
