"""Lab vežba 6 – Zadatak 8: maksimalni presek grafa

Čvorove grafa sa 16 čvorova, zadatog listom grana u Tabeli 4, treba podeliti
u dva skupa tako da broj grana koje povezuju čvorove iz različitih skupova
bude najveći.

Genetski algoritam sa vežbi (GA str. 12–20), sa koracima iz teksta vežbe:
početna populacija (pocetna_populacija), dobrota (fitnes), izbor roditelja
(rangiranje i rulet_selekcija), rekombinacija (ukrstanje_jedna_tacka),
mutacija (mutacija), zamena populacije (nova_generacija) i uslov za kraj
(broj generacija).
Kodiranje: binarno; i-ti gen označava skup (0 ili 1) kome pripada čvor i
(N = 16). Čvor i je na mestu i - 1 u hromozomu.
Dobrota: f = C / M, gde je C broj grana koje povezuju čvorove iz različitih
skupova (broj_grana_preseka), a M ukupan broj grana grafa.
Izbor roditelja: rangiranje (GA str. 25, EVO str. 34). Jedinke se sortiraju po
dobroti i dobijaju rangove 1..n, gde najlošija ima rang 1. Roditelj se bira
ruletom nad rangovima umesto nad dobrotama.
Zamena populacije: metod stabilnog stanja (EVO str. 36). Iz populacije se
izbacuje broj_zamenjenih najlošijih jedinki, roditelji se biraju među
preostalim (rangovi se računaju nad njima), a njihovi potomci zauzimaju
izbačena mesta.
Rekombinacija: pr = 70%, jedna tačka prelaska, kao na vežbama (GA str. 16).
Mutacija: svaki bit se invertuje sa verovatnoćom 2/N (GA str. 16, sa drugom
verovatnoćom).
Parametri: n = 100, 200 generacija.

Napomena: tekst vežbe ne kaže koliko jedinki menja metod stabilnog stanja.
Ovde se menja 20 od 100 (broj_zamenjenih=20): 80% populacije čine najbolje
jedinke prethodne generacije, kako traži predavanje (EVO str. 36).
"""

import random


def broj_grana_preseka(hromozom, grane):
    return sum(1 for a, b in grane if hromozom[a - 1] != hromozom[b - 1])


def fitnes(hromozom, grane):
    return broj_grana_preseka(hromozom, grane) / len(grane)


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


def ukrstanje_jedna_tacka(roditelj1, roditelj2):
    tacka = random.randint(1, len(roditelj1) - 1)
    potomak1 = roditelj1[:tacka] + roditelj2[tacka:]
    potomak2 = roditelj2[:tacka] + roditelj1[tacka:]
    return potomak1, potomak2


def mutacija(hromozom, verovatnoca_mutacije):
    return [1 - g if random.random() < verovatnoca_mutacije else g for g in hromozom]


def kreiranje_potomaka(populacija, rangovi, verovatnoca_ukrstanja, verovatnoca_mutacije):
    # rulet nad rangovima umesto nad dobrotama (EVO str. 34)
    r1 = rulet_selekcija(populacija, rangovi)
    r2 = rulet_selekcija(populacija, rangovi)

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
    rangovi = rangiranje([fitnesi[i] for i in ostaju])
    nova = [h[:] for h in preziveli]
    while len(nova) < len(populacija):
        for potomak in kreiranje_potomaka(preziveli, rangovi,
                                          verovatnoca_ukrstanja, verovatnoca_mutacije):
            if len(nova) < len(populacija):
                nova.append(potomak)
    return nova


def maksimalni_presek(grane, broj_cvorova, seed, velicina_populacije=100, broj_generacija=200,
                      verovatnoca_ukrstanja=0.7, broj_zamenjenih=20):
    random.seed(seed)
    verovatnoca_mutacije = 2 / broj_cvorova
    populacija = pocetna_populacija(velicina_populacije, broj_cvorova)
    najbolje_resenje, najbolji_fitnes = None, -1
    istorija = list()

    for generacija in range(broj_generacija):
        fitnesi = [fitnes(h, grane) for h in populacija]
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


def skupovi_u_tekst(hromozom):
    prvi = [cvor for cvor, g in enumerate(hromozom, 1) if g == 0]
    drugi = [cvor for cvor, g in enumerate(hromozom, 1) if g == 1]
    return f"Skup 0: {prvi}\nSkup 1: {drugi}"


if __name__ == "__main__":
    grane = [(1, 4), (1, 5), (1, 6), (1, 8), (1, 10), (1, 14), (2, 6), (2, 11),
             (2, 15), (3, 6), (3, 7), (3, 9), (3, 13), (3, 14), (3, 15), (3, 16),
             (4, 10), (4, 11), (5, 6), (5, 13), (5, 16), (6, 10), (7, 8), (7, 15),
             (7, 16), (8, 10), (8, 11), (8, 12), (9, 12), (10, 14), (12, 13), (13, 15)]
    preseci = list()
    for seed in range(1, 11):
        resenje, dobrota, istorija = maksimalni_presek(grane, 16, seed)
        presek = broj_grana_preseka(resenje, grane)
        preseci.append(presek)
        print(f"Pokretanje {seed} (seed = {seed})")
        print(istorija_u_tekst(istorija))
        print(skupovi_u_tekst(resenje))
        print(f"Dobrota: {dobrota:.6g}, broj grana u preseku: {presek} od {len(grane)}")
        print()
    print(f"Najveći presek u 10 pokretanja: {max(preseci)}"
          f" (pokretanje {preseci.index(max(preseci)) + 1})")
    print(f"Prosečan presek: {sum(preseci) / len(preseci)}")
