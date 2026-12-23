"""Lab vežba 6 – Zadatak 9: magični kvadrat 4×4

Matricu 4×4 treba popuniti brojevima od 1 do 16 (svaki tačno jednom) tako da
zbir u svim vrstama, svim kolonama i na obe dijagonale bude 34.

Genetski algoritam sa vežbi (GA str. 12–20), sa koracima iz teksta vežbe:
početna populacija (pocetna_populacija), dobrota (fitnes), izbor roditelja
(rangiranje i rulet_selekcija), rekombinacija (ukrstanje_dve_tacke), mutacija
(mutacija), zamena populacije (nova_generacija) i uslov za kraj (broj
generacija).
Kodiranje: permutaciono; i-ti gen je broj upisan u i-to polje matrice,
popunjavane vrsta po vrsta (N = 16).
Dobrota: f = 1 / (1 + S), gde je S zbir apsolutnih odstupanja od 34 zbirova
sve 4 vrste, 4 kolone i 2 dijagonale (odstupanje). Magični kvadrat ima S = 0.
Izbor roditelja: rangiranje (GA str. 25, EVO str. 34). Jedinke se sortiraju po
dobroti i dobijaju rangove 1..n, gde najlošija ima rang 1. Roditelj se bira
ruletom nad rangovima umesto nad dobrotama.
Zamena populacije: metod stabilnog stanja (EVO str. 36). Iz populacije se
izbacuje broj_zamenjenih najlošijih jedinki, roditelji se biraju među
preostalim (rangovi se računaju nad njima), a njihovi potomci zauzimaju
izbačena mesta.
Rekombinacija: pr = 100%, dve tačke prelaska. Maska ukrštanja ima jedinice
do prve tačke i od druge tačke (EVO str. 42), a 1 znači gen iz prvog
roditelja. Za permutaciono kodiranje (dopuna) potomak zadržava gene prvog
roditelja na mestima gde je u maski 1, a ostala mesta popunjava, s leva na
desno, brojevima koji fale, redom kojim su u drugom roditelju. To je
uopštenje jedne tačke prelaska sa EVO str. 47, pa hromozom ostaje permutacija.
Mutacija: svaki gen sa verovatnoćom 1/N menja mesto sa slučajno izabranim
drugim genom (EVO str. 53).
Parametri: n = 200, 500 generacija.

Napomena: tekst vežbe ne kaže koliko jedinki menja metod stabilnog stanja.
Ovde se menja 20 (broj_zamenjenih=20), kao u zadacima 1 i 8: 90% populacije
od 200 čine najbolje jedinke prethodne generacije, kako traži predavanje
(EVO str. 36). Algoritam ne mora naći magični kvadrat u svakom pokretanju,
pa main blok ispisuje u koliko od 10 pokretanja ga je našao.
"""

import random


def odstupanje(hromozom, zbir=34):
    n = int(len(hromozom) ** 0.5)
    vrste = [hromozom[i * n:(i + 1) * n] for i in range(n)]
    kolone = [hromozom[j::n] for j in range(n)]
    glavna_dijagonala = [hromozom[i * n + i] for i in range(n)]
    sporedna_dijagonala = [hromozom[i * n + n - 1 - i] for i in range(n)]
    linije = vrste + kolone + [glavna_dijagonala, sporedna_dijagonala]
    return sum(abs(sum(linija) - zbir) for linija in linije)


def fitnes(hromozom):
    return 1 / (1 + odstupanje(hromozom))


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


def magicni_kvadrat(n, seed, velicina_populacije=200, broj_generacija=500,
                    verovatnoca_ukrstanja=1.0, broj_zamenjenih=20):
    random.seed(seed)
    geni = list(range(1, n * n + 1))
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


def matrica_u_tekst(hromozom, n):
    return "\n".join(" ".join(f"{broj:2}" for broj in hromozom[i * n:(i + 1) * n])
                     for i in range(n))


if __name__ == "__main__":
    rezultati = list()
    for seed in range(1, 11):
        resenje, dobrota, istorija = magicni_kvadrat(4, seed)
        s = odstupanje(resenje)
        rezultati.append((s, seed, resenje))
        print(f"Pokretanje {seed} (seed = {seed})")
        print(istorija_u_tekst(istorija))
        print(matrica_u_tekst(resenje, 4))
        print(f"Dobrota: {dobrota:.6g}, zbir odstupanja S: {s}")
        print()
    najmanje, seed, resenje = min(rezultati)
    print(f"Najmanje odstupanje u 10 pokretanja: {najmanje} (pokretanje {seed})")
    print(f"Prosečno odstupanje: {sum(r[0] for r in rezultati) / len(rezultati)}")
    print(f"Magični kvadrat nađen u {sum(1 for r in rezultati if r[0] == 0)} od 10 pokretanja")
    print("Najbolje rešenje:")
    print(matrica_u_tekst(resenje, 4))
