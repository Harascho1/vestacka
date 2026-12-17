"""Lab vežba 6 – Zadatak 10: redosled poslova sa najmanjim kašnjenjem

Dvanaest poslova izvršava se na jednoj mašini, jedan za drugim, bez prekida,
počevši od trenutka 0. Posao i ima trajanje pi i krajnji rok di (Tabela 5).
Ako se posao i završi u trenutku Ci, njegovo kašnjenje je max(0, Ci - di).
Genetski algoritam traži redosled poslova sa najmanjim ukupnim kašnjenjem T.

Genetski algoritam sa vežbi (GA str. 12–20), sa koracima iz teksta vežbe:
početna populacija (pocetna_populacija), dobrota (fitnes), izbor roditelja
(rulet_selekcija), rekombinacija (ukrstanje_tri_tacke), mutacija (mutacija),
zamena populacije (nova_generacija) i uslov za kraj (broj generacija).
Kodiranje: permutaciono; hromozom je redosled izvršavanja poslova (N = 12).
Dobrota: f = 1 / (1 + T), gde je T zbir kašnjenja svih poslova
(ukupno_kasnjenje). Trenutke završetka daje accumulate nad trajanjima poslova
u redosledu iz hromozoma.
Izbor roditelja: rulet selekcija, kao na vežbama (GA str. 15).
Zamena populacije: elitizam, E = 2 (GA str. 17, EVO str. 37). Dve najbolje
jedinke prelaze u novu generaciju, a ostatak čine potomci.
Rekombinacija: pr = 90%, tri tačke prelaska. Maska ukrštanja ima jedinice do
prve tačke i od druge do treće tačke, a 1 znači gen iz prvog roditelja. Za
permutaciono kodiranje (dopuna) potomak zadržava gene prvog roditelja na
mestima gde je u maski 1, a ostala mesta popunjava, s leva na desno,
poslovima koji fale, redom kojim su u drugom roditelju. To je uopštenje jedne
tačke prelaska sa EVO str. 47, pa hromozom ostaje permutacija.
Mutacija: svaki gen sa verovatnoćom 1/N menja mesto sa slučajno izabranim
drugim genom (EVO str. 53).
Parametri: n = 100, 200 generacija.
"""

import random
from itertools import accumulate


def ukupno_kasnjenje(hromozom, trajanja, rokovi):
    zavrseci = accumulate(trajanja[posao - 1] for posao in hromozom)
    return sum(max(0, c - rokovi[posao - 1]) for posao, c in zip(hromozom, zavrseci))


def fitnes(hromozom, trajanja, rokovi):
    return 1 / (1 + ukupno_kasnjenje(hromozom, trajanja, rokovi))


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


def kasnjenje_poslova(trajanja, rokovi, seed, velicina_populacije=100, broj_generacija=200,
                      verovatnoca_ukrstanja=0.9, broj_elitnih=2):
    random.seed(seed)
    geni = list(range(1, len(trajanja) + 1))
    verovatnoca_mutacije = 1 / len(geni)
    populacija = pocetna_populacija(velicina_populacije, geni)
    najbolje_resenje, najbolji_fitnes = None, -1
    istorija = list()

    for generacija in range(broj_generacija):
        fitnesi = [fitnes(h, trajanja, rokovi) for h in populacija]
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


def raspored_u_tekst(hromozom, trajanja, rokovi):
    zavrseci = accumulate(trajanja[posao - 1] for posao in hromozom)
    return "\n".join(f"Posao {posao:2}: završetak {c:3}, rok {rokovi[posao - 1]:2},"
                     f" kašnjenje {max(0, c - rokovi[posao - 1])}"
                     for posao, c in zip(hromozom, zavrseci))


if __name__ == "__main__":
    trajanja = [9, 7, 6, 4, 4, 2, 7, 9, 3, 7, 2, 8]
    rokovi = [23, 58, 41, 59, 40, 23, 23, 28, 16, 20, 21, 45]
    kasnjenja = list()
    for seed in range(1, 11):
        resenje, dobrota, istorija = kasnjenje_poslova(trajanja, rokovi, seed)
        t = ukupno_kasnjenje(resenje, trajanja, rokovi)
        kasnjenja.append(t)
        print(f"Pokretanje {seed} (seed = {seed})")
        print(istorija_u_tekst(istorija))
        print("Redosled poslova:", resenje)
        print(raspored_u_tekst(resenje, trajanja, rokovi))
        print(f"Dobrota: {dobrota:.6g}, ukupno kašnjenje T: {t}")
        print()
    print(f"Najmanje ukupno kašnjenje u 10 pokretanja: {min(kasnjenja)}"
          f" (pokretanje {kasnjenja.index(min(kasnjenja)) + 1})")
    print(f"Prosečno ukupno kašnjenje: {sum(kasnjenja) / len(kasnjenja)}")
