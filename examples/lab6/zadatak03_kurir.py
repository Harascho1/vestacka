"""Lab vežba 6 – Zadatak 3: kurir, put bez povratka u skladište

Kurir polazi iz skladišta u gradu 1, obilazi preostalih 14 gradova iz Tabele 1
i ne vraća se u skladište. Rastojanje je Euklidsko. Genetski algoritam traži
najkraći put.

Genetski algoritam sa vežbi (GA str. 12–20), sa koracima iz teksta vežbe:
početna populacija (pocetna_populacija), dobrota (fitnes), izbor roditelja
(rulet_selekcija), rekombinacija (ukrstanje_tri_tacke), mutacija (mutacija),
zamena populacije (nova_generacija) i uslov za kraj (broj generacija).
Kodiranje: permutaciono; hromozom je redosled obilaska gradova 2–15 (N = 14),
a skladište se pri računanju dužine puta dodaje na početak.
Dobrota: f = 1 / D², gde je D dužina puta od skladišta do poslednjeg grada.
Izbor roditelja: rulet selekcija, kao na vežbama (GA str. 15).
Zamena populacije: elitizam, E = 2 (GA str. 17, EVO str. 37). Dve najbolje
jedinke prelaze u novu generaciju, a ostatak čine potomci.
Rekombinacija: pr = 80%, tri tačke prelaska. Maska ukrštanja ima jedinice do
prve tačke i od druge do treće tačke, a 1 znači gen iz prvog roditelja. Za
permutaciono kodiranje (dopuna) potomak zadržava gene prvog roditelja na
mestima gde je u maski 1, a ostala mesta popunjava, s leva na desno,
gradovima koji fale, redom kojim su u drugom roditelju. To je uopštenje jedne
tačke prelaska sa EVO str. 47, pa hromozom ostaje permutacija.
Mutacija: svaki gen sa verovatnoćom 1/N menja mesto sa slučajno izabranim
drugim genom (EVO str. 53).
Parametri: n = 100, 300 generacija.
"""

import random


def rastojanje(prvi, drugi):
    return ((prvi[0] - drugi[0]) ** 2 + (prvi[1] - drugi[1]) ** 2) ** 0.5


def duzina_puta(hromozom, gradovi, skladiste):
    put = [skladiste] + hromozom
    return sum(rastojanje(gradovi[a], gradovi[b]) for a, b in zip(put, put[1:]))


def fitnes(hromozom, gradovi, skladiste):
    return 1 / duzina_puta(hromozom, gradovi, skladiste) ** 2


def slucajna_jedinka(geni):
    return random.sample(geni, len(geni))


def pocetna_populacija(velicina, geni):
    return [slucajna_jedinka(geni) for _ in range(velicina)]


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


def dopuna(roditelj1, roditelj2, maska):
    zadrzani = [g for g, m in zip(roditelj1, maska) if m == 1]
    ostali = iter([g for g in roditelj2 if g not in zadrzani])
    return [g if m == 1 else next(ostali) for g, m in zip(roditelj1, maska)]


def ukrstanje_tri_tacke(roditelj1, roditelj2):
    prva, druga, treca = sorted(random.sample(range(1, len(roditelj1)), 3))
    maska = [1 if i < prva or druga <= i < treca else 0 for i in range(len(roditelj1))]
    potomak1 = dopuna(roditelj1, roditelj2, maska)
    potomak2 = dopuna(roditelj2, roditelj1, maska)
    return potomak1, potomak2


def mutacija(hromozom, verovatnoca_mutacije):
    potomak = hromozom[:]
    for i in range(len(potomak)):
        if random.random() < verovatnoca_mutacije:
            j = random.choice([k for k in range(len(potomak)) if k != i])
            potomak[i], potomak[j] = potomak[j], potomak[i]
    return potomak


def elitizam(populacija, fitnesi, broj_elitnih):
    poredak = sorted(range(len(populacija)), key=lambda i: fitnesi[i], reverse=True)
    return [populacija[i][:] for i in poredak[:broj_elitnih]]


def kreiranje_potomaka(populacija, fitnesi, verovatnoca_ukrstanja, verovatnoca_mutacije):
    r1 = rulet_selekcija(populacija, fitnesi)
    r2 = rulet_selekcija(populacija, fitnesi)

    if random.random() < verovatnoca_ukrstanja:
        p1, p2 = ukrstanje_tri_tacke(r1, r2)
    else:
        p1, p2 = r1[:], r2[:]
    potomak1 = mutacija(p1, verovatnoca_mutacije)
    potomak2 = mutacija(p2, verovatnoca_mutacije)

    return potomak1, potomak2


def nova_generacija(populacija, fitnesi, broj_elitnih, verovatnoca_ukrstanja,
                    verovatnoca_mutacije):
    nova = elitizam(populacija, fitnesi, broj_elitnih)
    while len(nova) < len(populacija):
        for potomak in kreiranje_potomaka(populacija, fitnesi,
                                          verovatnoca_ukrstanja, verovatnoca_mutacije):
            if len(nova) < len(populacija):
                nova.append(potomak)
    return nova


def kurir(gradovi, skladiste, seed, velicina_populacije=100, broj_generacija=300,
          verovatnoca_ukrstanja=0.8, broj_elitnih=2):
    random.seed(seed)
    geni = [grad for grad in gradovi.keys() if grad != skladiste]
    verovatnoca_mutacije = 1 / len(geni)
    populacija = pocetna_populacija(velicina_populacije, geni)
    najbolje_resenje, najbolji_fitnes = None, -1
    istorija = list()

    for generacija in range(broj_generacija):
        fitnesi = [fitnes(h, gradovi, skladiste) for h in populacija]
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
    gradovi = {1: (55, 25), 2: (65, 10), 3: (15, 90), 4: (20, 60), 5: (95, 10),
               6: (85, 35), 7: (10, 15), 8: (70, 70), 9: (15, 40), 10: (70, 10),
               11: (95, 20), 12: (40, 95), 13: (10, 95), 14: (95, 65), 15: (10, 40)}
    duzine = list()
    for seed in range(1, 11):
        resenje, dobrota, istorija = kurir(gradovi, 1, seed)
        duzina = duzina_puta(resenje, gradovi, 1)
        duzine.append(duzina)
        print(f"Pokretanje {seed} (seed = {seed})")
        print(istorija_u_tekst(istorija))
        print("Put:", " -> ".join(str(grad) for grad in [1] + resenje))
        print(f"Dobrota: {dobrota:.6g}, dužina puta: {duzina:.2f}")
        print()
    print(f"Najkraći put u 10 pokretanja: {min(duzine):.2f}"
          f" (pokretanje {duzine.index(min(duzine)) + 1})")
    print(f"Prosečna dužina puta: {sum(duzine) / len(duzine):.2f}")
