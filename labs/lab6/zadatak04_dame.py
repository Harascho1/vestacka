"""Lab vežba 6 – Zadatak 4: 12 dama na tabli 12×12

Na šahovsku tablu 12×12 treba rasporediti 12 dama tako da se međusobno ne
napadaju. Vrste i kolone se broje od 1, kao na slajdovima CSP.

Genetski algoritam sa vežbi (GA str. 12–20), sa koracima iz teksta vežbe:
početna populacija (pocetna_populacija), dobrota (fitnes), izbor roditelja
(rangiranje i rulet_selekcija), rekombinacija (ukrstanje_dve_tacke), mutacija
(mutacija), zamena populacije (nova_generacija) i uslov za kraj (broj
generacija).
Kodiranje: permutaciono; i-ti gen je kolona dame u i-toj vrsti (N = 12). Zato
se dame nikad ne napadaju po vrstama i kolonama.
Dobrota: f = 1 / (1 + K), gde je K broj parova dama koje se napadaju po
dijagonalama (broj_napada).
Izbor roditelja: rangiranje (GA str. 25, EVO str. 34). Jedinke se sortiraju po
dobroti i dobijaju rangove 1..n, gde najlošija ima rang 1. Roditelj se bira
ruletom nad rangovima umesto nad dobrotama.
Zamena populacije: zamena cele populacije (GA str. 23). Novu generaciju čine
samo potomci, pa se najbolje rešenje pamti posebno, kroz sve generacije.
Rekombinacija: pr = 90%, dve tačke prelaska. Maska ukrštanja ima jedinice
do prve tačke i od druge tačke (EVO str. 42), a 1 znači gen iz prvog
roditelja. Za permutaciono kodiranje (dopuna) potomak zadržava gene prvog
roditelja na mestima gde je u maski 1, a ostala mesta popunjava, s leva na
desno, kolonama koje fale, redom kojim su u drugom roditelju. To je uopštenje
jedne tačke prelaska sa EVO str. 47, pa hromozom ostaje permutacija.
Mutacija: svaki gen sa verovatnoćom 1/N menja mesto sa slučajno izabranim
drugim genom (EVO str. 53).
Parametri: n = 100, 200 generacija.
"""

import random


def broj_napada(hromozom):
    return sum(1 for i in range(len(hromozom)) for j in range(i + 1, len(hromozom))
               if abs(hromozom[i] - hromozom[j]) == j - i)


def fitnes(hromozom):
    return 1 / (1 + broj_napada(hromozom))


def slucajna_jedinka(geni):
    return random.sample(geni, len(geni))


def pocetna_populacija(velicina, geni):
    return [slucajna_jedinka(geni) for _ in range(velicina)]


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


def dopuna(roditelj1, roditelj2, maska):
    zadrzani = [g for g, m in zip(roditelj1, maska) if m == 1]
    ostali = iter([g for g in roditelj2 if g not in zadrzani])
    return [g if m == 1 else next(ostali) for g, m in zip(roditelj1, maska)]


def ukrstanje_dve_tacke(roditelj1, roditelj2):
    prva, druga = sorted(random.sample(range(1, len(roditelj1)), 2))
    maska = [0 if prva <= i < druga else 1 for i in range(len(roditelj1))]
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


def nova_generacija(populacija, fitnesi, verovatnoca_ukrstanja, verovatnoca_mutacije):
    nova = list()
    rangovi = rangiranje(fitnesi)
    while len(nova) < len(populacija):
        for potomak in kreiranje_potomaka(populacija, rangovi,
                                          verovatnoca_ukrstanja, verovatnoca_mutacije):
            if len(nova) < len(populacija):
                nova.append(potomak)
    return nova


def dame(n, seed, velicina_populacije=100, broj_generacija=200, verovatnoca_ukrstanja=0.9):
    random.seed(seed)
    geni = list(range(1, n + 1))
    verovatnoca_mutacije = 1 / len(geni)
    populacija = pocetna_populacija(velicina_populacije, geni)
    najbolje_resenje, najbolji_fitnes = None, -1
    istorija = list()

    for generacija in range(broj_generacija):
        fitnesi = [fitnes(h) for h in populacija]
        najbolji = max(range(len(populacija)), key=lambda i: fitnesi[i])
        if fitnesi[najbolji] > najbolji_fitnes:
            najbolje_resenje, najbolji_fitnes = populacija[najbolji][:], fitnesi[najbolji]
        istorija.append((generacija, fitnesi[najbolji], sum(fitnesi) / len(fitnesi)))
        populacija = nova_generacija(populacija, fitnesi,
                                     verovatnoca_ukrstanja, verovatnoca_mutacije)

    return najbolje_resenje, najbolji_fitnes, istorija


def istorija_u_tekst(istorija, korak=20):
    redovi = list()
    for generacija, najbolja, prosecna in istorija:
        if generacija % korak == 0 or generacija == len(istorija) - 1:
            redovi.append(f"Generacija {generacija:3} | najbolja dobrota: {najbolja:.6g}"
                          f" | prosečna dobrota: {prosecna:.6g}")
    return "\n".join(redovi)


def tabla_u_tekst(hromozom):
    return "\n".join(" ".join("D" if kolona == hromozom[vrsta] else "."
                              for kolona in range(1, len(hromozom) + 1))
                     for vrsta in range(len(hromozom)))


if __name__ == "__main__":
    rezultati = list()
    for seed in range(1, 11):
        resenje, dobrota, istorija = dame(12, seed)
        napadi = broj_napada(resenje)
        rezultati.append((napadi, seed, resenje))
        print(f"Pokretanje {seed} (seed = {seed})")
        print(istorija_u_tekst(istorija))
        print("Kolone dama po vrstama:", resenje)
        print(f"Dobrota: {dobrota:.6g}, broj parova koji se napadaju: {napadi}")
        print()
    najmanje, seed, resenje = min(rezultati)
    print(f"Najmanje parova koji se napadaju u 10 pokretanja: {najmanje} (pokretanje {seed})")
    print("Prosečan broj parova koji se napadaju:",
          sum(r[0] for r in rezultati) / len(rezultati))
    print(f"Rešenje bez napada nađeno u {sum(1 for r in rezultati if r[0] == 0)} od 10 pokretanja")
    print("Najbolje rešenje na tabli:")
    print(tabla_u_tekst(resenje))
