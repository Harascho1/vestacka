"""Lab vežba 6 – Zadatak 1: putujući trgovac, rulet selekcija i stabilno stanje

Putujući trgovac obilazi 15 gradova iz Tabele 1 i vraća se u polazni grad.
Rastojanje je Euklidsko. Genetski algoritam traži najkraći zatvoren put.

Genetski algoritam sa vežbi (GA str. 12–20), sa koracima iz teksta vežbe:
početna populacija (pocetna_populacija), dobrota (fitnes), izbor roditelja
(rulet_selekcija), rekombinacija (ukrstanje_jedna_tacka), mutacija (mutacija),
zamena populacije (nova_generacija) i uslov za kraj (broj generacija).
Kodiranje: permutaciono; hromozom je redosled obilaska gradova (N = 15), a
povratak u prvi grad iz hromozoma se podrazumeva.
Dobrota: f = 1 / D, gde je D dužina zatvorenog puta.
Izbor roditelja: rulet selekcija, kao na vežbama (GA str. 15).
Zamena populacije: metod stabilnog stanja (EVO str. 36). Iz populacije se
izbacuje broj_zamenjenih najlošijih jedinki, roditelji se biraju među
preostalim, a njihovi potomci zauzimaju izbačena mesta.
Rekombinacija: pr = 90%, jedna tačka prelaska za permutaciono kodiranje (EVO
str. 47): potomak uzima gradove prvog roditelja do tačke, a ostale gradove
redom kojim su u drugom roditelju.
Mutacija: svaki gen sa verovatnoćom 1/N menja mesto sa slučajno izabranim
drugim genom (EVO str. 53), pa hromozom ostaje permutacija.
Parametri: n = 100, 300 generacija.

Napomena: tekst vežbe ne kaže koliko jedinki menja metod stabilnog stanja.
Ovde se menja 20 od 100 (broj_zamenjenih=20): 80% populacije čine najbolje
jedinke prethodne generacije, kako traži predavanje (EVO str. 36).
"""

import random


def rastojanje(prvi, drugi):
    return ((prvi[0] - drugi[0]) ** 2 + (prvi[1] - drugi[1]) ** 2) ** 0.5


def duzina_puta(hromozom, gradovi):
    put = hromozom + hromozom[:1]
    return sum(rastojanje(gradovi[a], gradovi[b]) for a, b in zip(put, put[1:]))


def fitnes(hromozom, gradovi):
    return 1 / duzina_puta(hromozom, gradovi)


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


def ukrstanje_jedna_tacka(roditelj1, roditelj2):
    tacka = random.randint(1, len(roditelj1) - 1)
    potomak1 = roditelj1[:tacka] + [g for g in roditelj2 if g not in roditelj1[:tacka]]
    potomak2 = roditelj2[:tacka] + [g for g in roditelj1 if g not in roditelj2[:tacka]]
    return potomak1, potomak2


def mutacija(hromozom, verovatnoca_mutacije):
    potomak = hromozom[:]
    for i in range(len(potomak)):
        if random.random() < verovatnoca_mutacije:
            j = random.choice([k for k in range(len(potomak)) if k != i])
            potomak[i], potomak[j] = potomak[j], potomak[i]
    return potomak


def kreiranje_potomaka(populacija, fitnesi, verovatnoca_ukrstanja, verovatnoca_mutacije):
    r1 = rulet_selekcija(populacija, fitnesi)
    r2 = rulet_selekcija(populacija, fitnesi)

    if random.random() < verovatnoca_ukrstanja:
        p1, p2 = ukrstanje_jedna_tacka(r1, r2)
    else:
        p1, p2 = r1[:], r2[:]
    potomak1 = mutacija(p1, verovatnoca_mutacije)
    potomak2 = mutacija(p2, verovatnoca_mutacije)

    return potomak1, potomak2


def nova_generacija(populacija, fitnesi, broj_zamenjenih, verovatnoca_ukrstanja,
                    verovatnoca_mutacije):
    poredak = sorted(range(len(populacija)), key=lambda i: fitnesi[i], reverse=True)
    ostaju = poredak[:len(populacija) - broj_zamenjenih]
    preziveli = [populacija[i] for i in ostaju]
    fitnesi_prezivelih = [fitnesi[i] for i in ostaju]
    nova = [h[:] for h in preziveli]
    while len(nova) < len(populacija):
        for potomak in kreiranje_potomaka(preziveli, fitnesi_prezivelih,
                                          verovatnoca_ukrstanja, verovatnoca_mutacije):
            if len(nova) < len(populacija):
                nova.append(potomak)
    return nova


def putujuci_trgovac_rulet(gradovi, seed, velicina_populacije=100, broj_generacija=300,
                           verovatnoca_ukrstanja=0.9, broj_zamenjenih=20):
    random.seed(seed)
    geni = list(gradovi.keys())
    verovatnoca_mutacije = 1 / len(geni)
    populacija = pocetna_populacija(velicina_populacije, geni)
    najbolje_resenje, najbolji_fitnes = None, -1
    istorija = list()

    for generacija in range(broj_generacija):
        fitnesi = [fitnes(h, gradovi) for h in populacija]
        najbolji = max(range(len(populacija)), key=lambda i: fitnesi[i])
        if fitnesi[najbolji] > najbolji_fitnes:
            najbolje_resenje, najbolji_fitnes = populacija[najbolji][:], fitnesi[najbolji]
        istorija.append((generacija, fitnesi[najbolji], sum(fitnesi) / len(fitnesi)))
        populacija = nova_generacija(populacija, fitnesi, broj_zamenjenih,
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
        resenje, dobrota, istorija = putujuci_trgovac_rulet(gradovi, seed)
        duzina = duzina_puta(resenje, gradovi)
        duzine.append(duzina)
        print(f"Pokretanje {seed} (seed = {seed})")
        print(istorija_u_tekst(istorija))
        print("Put:", " -> ".join(str(grad) for grad in resenje + resenje[:1]))
        print(f"Dobrota: {dobrota:.6g}, dužina puta: {duzina:.2f}")
        print()
    print(f"Najkraći put u 10 pokretanja: {min(duzine):.2f}"
          f" (pokretanje {duzine.index(min(duzine)) + 1})")
    print(f"Prosečna dužina puta: {sum(duzine) / len(duzine):.2f}")
