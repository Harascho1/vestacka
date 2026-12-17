"""Lab vežba 6 – Zadatak 5: bojenje grafa sa tri boje

Čvorove grafa sa 15 čvorova, zadatog listom grana u Tabeli 2, treba obojiti
sa tri boje (crvena, zelena i plava) tako da nikoja dva susedna čvora nemaju
istu boju.

Genetski algoritam sa vežbi (GA str. 12–20), sa koracima iz teksta vežbe:
početna populacija (pocetna_populacija), dobrota (fitnes), izbor roditelja
(rulet_selekcija), rekombinacija (ukrstanje_jedna_tacka), mutacija (mutacija),
zamena populacije (nova_generacija) i uslov za kraj (broj generacija).
Kodiranje: celobrojno; i-ti gen ima vrednost 0, 1 ili 2 i predstavlja boju
čvora i (N = 15). Čvor i je na mestu i - 1 u hromozomu.
Dobrota: f = 1 / (1 + K), gde je K broj grana čiji čvorovi imaju istu boju
(broj_sukoba).
Izbor roditelja: rulet selekcija, kao na vežbama (GA str. 15).
Zamena populacije: zamena cele populacije (GA str. 23). Novu generaciju čine
samo potomci, pa se najbolje rešenje pamti posebno, kroz sve generacije.
Rekombinacija: pr = 90%, jedna tačka prelaska, kao na vežbama (GA str. 16).
Mutacija: svaki gen sa verovatnoćom 1/N dobija drugu, slučajno izabranu boju.
Celobrojni gen nema invertovanje kao bit, pa je ovo kodiranje vrednostima
(EVO str. 54): menja se vrednost gena, a nova vrednost je iz istog domena.
Parametri: n = 100, 200 generacija.

Napomena: čvor 15 nije ni u jednoj grani Tabele 2, pa njegova boja ne utiče
na dobrotu i u rešenju može biti bilo koja.
"""

import random


def broj_sukoba(hromozom, grane):
    return sum(1 for a, b in grane if hromozom[a - 1] == hromozom[b - 1])


def fitnes(hromozom, grane):
    return 1 / (1 + broj_sukoba(hromozom, grane))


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


def ukrstanje_jedna_tacka(roditelj1, roditelj2):
    tacka = random.randint(1, len(roditelj1) - 1)
    potomak1 = roditelj1[:tacka] + roditelj2[tacka:]
    potomak2 = roditelj2[:tacka] + roditelj1[tacka:]
    return potomak1, potomak2


def mutacija(hromozom, verovatnoca_mutacije, vrednosti):
    return [random.choice([v for v in vrednosti if v != g])
            if random.random() < verovatnoca_mutacije else g for g in hromozom]


def kreiranje_potomaka(populacija, fitnesi, verovatnoca_ukrstanja, verovatnoca_mutacije,
                       vrednosti):
    r1 = rulet_selekcija(populacija, fitnesi)
    r2 = rulet_selekcija(populacija, fitnesi)

    if random.random() < verovatnoca_ukrstanja:
        p1, p2 = ukrstanje_jedna_tacka(r1, r2)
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


def bojenje_grafa(grane, broj_cvorova, seed, boje=(0, 1, 2), velicina_populacije=100,
                  broj_generacija=200, verovatnoca_ukrstanja=0.9):
    random.seed(seed)
    verovatnoca_mutacije = 1 / broj_cvorova
    populacija = pocetna_populacija(velicina_populacije, broj_cvorova, boje)
    najbolje_resenje, najbolji_fitnes = None, -1
    istorija = list()

    for generacija in range(broj_generacija):
        fitnesi = [fitnes(h, grane) for h in populacija]
        najbolji = max(range(len(populacija)), key=lambda i: fitnesi[i])
        if fitnesi[najbolji] > najbolji_fitnes:
            najbolje_resenje, najbolji_fitnes = populacija[najbolji][:], fitnesi[najbolji]
        istorija.append((generacija, fitnesi[najbolji], sum(fitnesi) / len(fitnesi)))
        populacija = nova_generacija(populacija, fitnesi, verovatnoca_ukrstanja,
                                     verovatnoca_mutacije, boje)

    return najbolje_resenje, najbolji_fitnes, istorija


def istorija_u_tekst(istorija, korak=20):
    redovi = list()
    for generacija, najbolja, prosecna in istorija:
        if generacija % korak == 0 or generacija == len(istorija) - 1:
            redovi.append(f"Generacija {generacija:3} | najbolja dobrota: {najbolja:.6g}"
                          f" | prosečna dobrota: {prosecna:.6g}")
    return "\n".join(redovi)


def bojenje_u_tekst(hromozom, imena_boja):
    return ", ".join(f"{cvor}: {imena_boja[boja]}" for cvor, boja in enumerate(hromozom, 1))


if __name__ == "__main__":
    grane = [(1, 2), (1, 7), (1, 10), (1, 11), (2, 6), (2, 7),
             (2, 9), (2, 14), (3, 4), (3, 8), (3, 11), (4, 7),
             (4, 8), (4, 9), (4, 11), (4, 13), (5, 6), (5, 8),
             (5, 11), (6, 8), (7, 8), (7, 11), (7, 12), (9, 11),
             (9, 14), (10, 11), (10, 12), (10, 13), (10, 14), (11, 14)]
    imena_boja = ("crvena", "zelena", "plava")
    rezultati = list()
    for seed in range(1, 11):
        resenje, dobrota, istorija = bojenje_grafa(grane, 15, seed)
        sukobi = broj_sukoba(resenje, grane)
        rezultati.append((sukobi, seed, resenje))
        print(f"Pokretanje {seed} (seed = {seed})")
        print(istorija_u_tekst(istorija))
        print("Boje čvorova:", bojenje_u_tekst(resenje, imena_boja))
        print(f"Dobrota: {dobrota:.6g}, broj grana sa istom bojom: {sukobi}")
        print()
    najmanje, seed, resenje = min(rezultati)
    print(f"Najmanje grana sa istom bojom u 10 pokretanja: {najmanje} (pokretanje {seed})")
    print("Prosečan broj grana sa istom bojom:",
          sum(r[0] for r in rezultati) / len(rezultati))
    print(f"Ispravno bojenje nađeno u {sum(1 for r in rezultati if r[0] == 0)} od 10 pokretanja")
