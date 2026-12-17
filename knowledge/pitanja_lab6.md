# Moguća pitanja za odbranu – lab vežba 6 (genetski algoritmi)

Pitanja i odgovori o genetskom algoritmu, sa poređenjima na zadatku 1 (putujući trgovac).
Pitanja su podeljena u pet delova:

1. algoritam,
2. pojmovi,
3. operatori,
4. rezultati,
5. kod.

Odgovor je sakriven ispod „Odgovor”, pa prvo odgovori sam. Odgovori se odnose na rešenja u
[`examples/lab6`](../examples/lab6). Pravila i odluke su u [pravila/genetski.md](pravila/genetski.md),
a pojmovi za svaki zadatak, sa primerima, u [lab6_pojmovi.md](lab6_pojmovi.md). Svi odgovori
ukratko, za brzo ponavljanje: [skriptica_lab6.md](skriptica_lab6.md).

---

## 1. Algoritam

**1.1. Kako funkcioniše genetski algoritam?**

<details><summary>Odgovor</summary>

Po slajdu GA str. 2, algoritam napravi slučajnu populaciju od n hromozoma i izračuna dobrotu
svakog. Novu populaciju pravi tako što bira dva roditelja prema dobroti (veća dobrota, veća
šansa), od njih pravi potomka (rekombinacija), potomka mutira sa nekom verovatnoćom i dodaje ga u
novu populaciju. Nova populacija zamenjuje staru, pa se sve ponavlja od računanja dobrote dok se
ne ispuni uslov za kraj. Tada algoritam vraća najbolje rešenje.

</details>

**1.2. Šta znači da je genetski algoritam stohastički?**

<details><summary>Odgovor</summary>

Algoritam koristi slučajne brojeve, pa dva pokretanja sa istim ulazom mogu da daju različit
rezultat. Zato vežba traži 10 pokretanja i najbolji i prosečan rezultat. Isti `seed` daje iste
slučajne brojeve, pa i isti rezultat. Detalji:
[genetski.md](pravila/genetski.md#stohastički-algoritam).

</details>

**1.3. Ako je n = 100, a broj generacija 300, da li se kod pokreće 300 puta?**

<details><summary>Odgovor</summary>

Ne. Program se pokreće jednom, a petlja `for generacija in range(broj_generacija)` u funkciji
prođe 300 generacija (ciklusa). Populacija u svakoj generaciji ima tačno 100 hromozoma. `main`
blok zove funkciju 10 puta (`seed` 1–10), pa je ukupno 10 × 300 generacija.

</details>

## 2. Pojmovi

**2.1. Šta je hromozom?**

<details><summary>Odgovor</summary>

Hromozom je jedno moguće rešenje problema. U zadatku 1 to je jedan ceo zatvoren put kroz svih 15
gradova. Tako je u svim zadacima (raspored dama, bojenje, par (x, y), raspored poslova). Moguće
rešenje ne mora da bude ispravno ni dobro: dame mogu da se napadaju (K > 0), a kvadrat ne mora
da bude magičan (S > 0).

</details>

**2.2. Šta je populacija?**

<details><summary>Odgovor</summary>

Populacija je skup od n mogućih rešenja koja algoritam drži u isto vreme. U zadatku 1 to je 100
različitih puteva. Svaka generacija je nova populacija, nastala od boljih rešenja prethodne.

</details>

**2.3. Odakle dolazi prvih 100 hromozoma?**

<details><summary>Odgovor</summary>

Slučajno. `pocetna_populacija` pravi 100 slučajnih redosleda gradova (`random.sample`), i to je
generacija 0. Zato je prva generacija loša (dužine oko 1000), a bolja rešenja nastaju tek
rekombinacijom i mutacijom.

</details>

**2.4. Šta je dobrota?**

<details><summary>Odgovor</summary>

Dobrota je broj koji kaže koliko je hromozom dobro rešenje: što je veća, to je rešenje bolje.
Ne kaže samo da li je rešenje ispravno, nego i koliko je dobro. U zadatku 1 je svaki put
ispravan, a dobrota f = 1 / D pokazuje koliko je kratak.

</details>

**2.5. Koliko ima mogućih rešenja za 15 gradova?**

<details><summary>Odgovor</summary>

Različitih hromozoma ima 15! = 1 307 674 368 000. Jedan zatvoren put može da počne iz bilo kog od
15 gradova i da se obiđe u oba smera, pa je različitih puteva 15! / (15 · 2) = 14! / 2 =
43 589 145 600.

</details>

**2.6. Da li populacija čuva 100 najboljih od svih mogućih rešenja?**

<details><summary>Odgovor</summary>

Ne. Algoritam u svakom trenutku drži samo 100 rešenja, ali to su trenutna rešenja, a ne 100
najboljih od svih mogućih. Na početku su slučajna, a kroz generacije su sve bolja. U zadatku 1
algoritam ukupno isproba 6 080 hromozoma (100 početnih i po 20 novih u svakoj od ostalih 299
generacija). To je mali deo od 43,6 milijardi puteva, pa genetski algoritam ne garantuje optimum.

</details>

**2.7. Koliko hromozoma ima na kraju?**

<details><summary>Odgovor</summary>

I dalje 100, jer je populacija uvek iste veličine. 6 080 je ukupan broj rešenja koja je algoritam
isprobao kroz svih 300 generacija. Slabija rešenja su usput izbačena.

</details>

## 3. Operatori

**3.1. Zadatak 1 bira roditelje ruletom, a zadatak 2 rangiranjem. Šta je razlika u praksi i u
kodu?**

<details><summary>Odgovor</summary>

Kod ruleta je šansa srazmerna dobroti, pa putevi slične dužine (npr. 340 i 350) imaju skoro istu
šansu. Kod rangiranja je šansa srazmerna mestu na listi: najbolji od 100 puteva ima rang 100, a
najlošiji rang 1. Zato najbolji uvek ima 100 puta veću šansu od najlošijeg, koliko god im dužine
bile blizu.

U kodu zadatak 1 zove `rulet_selekcija(populacija, fitnesi)`. Zadatak 2 u `nova_generacija`
prvo izračuna `rangovi = rangiranje(fitnesi)`, pa zove istu funkciju sa rangovima umesto dobrota:
`rulet_selekcija(populacija, rangovi)`.

</details>

**3.2. Šta je rekombinacija?**

<details><summary>Odgovor</summary>

Rekombinacija (ukrštanje) od dva roditelja pravi potomka koji neke gene uzima od jednog, a neke od
drugog roditelja (EVO str. 21). Od dva hromozoma (niza) nastaju dva nova, jer drugi potomak uzme
delove obrnuto. U zadatku 1 potomak uzima gradove prvog roditelja do tačke prelaska, a ostale
gradove redom kojim su u drugom roditelju. Primer sa slajda (GA str. 33): roditelji `14325` i
`53241`, sa tačkom posle 3. gena, daju potomke `14352` i `53214`.

</details>

**3.3. Šta je mutacija i kada se dešava?**

<details><summary>Odgovor</summary>

Mutacija je mala slučajna promena jednog hromozoma, posle rekombinacije. Ona unosi nešto novo u
populaciju, da sva rešenja ne zaglave u istom lokalnom optimumu. U zadatku 1 to je zamena mesta
dva grada, npr. `14352` → `15342` (GA str. 34).

Dešava se potpuno slučajno: u svakoj generaciji svaki gen svakog novog potomka ima šansu 1/N (u
zadatku 1 to je 1/15) da mutira. Potomak zato u proseku dobije oko jednu mutaciju, a nekad
nijednu ili dve. Jedinke koje se samo prenesu u novu generaciju (elitne i preživele) ne mutiraju.

</details>

**3.4. Šta se menja od zadatka do zadatka? Da li je zamena populacije glavna fora algoritma?**

<details><summary>Odgovor</summary>

Ne. Od zadatka do zadatka se menjaju svi operatori (izbor roditelja, zamena populacije, broj
tačaka prelaska, pr, n), a najviše kodiranje i dobrota, jer one zavise od problema. Glavna fora je
ista u svim zadacima: bolja rešenja češće postaju roditelji, pa se njihovi delovi kombinuju i malo
menjaju. Zamena populacije samo određuje koliko starih rešenja preživi: 2 kod elitizma, 80 od 100
kod stabilnog stanja i nijedno kod zamene cele populacije.

</details>

**3.5. Ako je zamena populacije elitizam sa E = 2, da li ta dva hromozoma prave 98 potomaka?**

<details><summary>Odgovor</summary>

Ne. E = 2 znači da se dva najbolja hromozoma samo prepišu u novu generaciju, bez izmene. Ostalih
98 su potomci roditelja koje rulet ili rangiranje bira iz cele populacije, sa novim parom za svaka
dva potomka. Elitni hromozomi mogu da budu roditelji, ali ne jedini.

</details>

**3.6. Koliko potomaka daje jedan par i može li isti hromozom da bude u više parova?**

<details><summary>Odgovor</summary>

Svaki izabrani par daje 2 potomka, pa 98 potomaka nastaje od 49 parova. Izbor roditelja se
ponavlja za svaki par i niko se ne izbacuje iz izbora. Zato isti hromozom (naročito dobar) može da
bude u više parova, sa različitim partnerima, pa čak i oba roditelja u istom paru.

</details>

**3.7. Koliko parova treba za E = 1, 2, 3 ili 4?**

<details><summary>Odgovor</summary>

Treba 100 − E potomaka, odnosno (100 − E) / 2 parova, zaokruženo naviše. Kad je 100 − E neparno,
drugi potomak poslednjeg para se odbacuje:

| E | Potomaka | Parova | Odbačeno |
|---|---|---|---|
| 1 | 99 | 50 | 1 |
| 2 | 98 | 49 | 0 |
| 3 | 97 | 49 | 1 |
| 4 | 96 | 48 | 0 |

To radi `nova_generacija` sa slajda (GA str. 19): `if len(nova) < len(populacija):
nova.append(potomak)` dodaje potomka samo dok populacija nije puna.

</details>

**3.8. Da li `kreiranje_potomaka` uvek vraća dva potomka i gde to piše?**

<details><summary>Odgovor</summary>

Da, u svih 10 zadataka vraća `potomak1, potomak2`. Kad rekombinacija ne prođe (verovatnoća
1 − pr), potomci su kopije roditelja, ali ih je i tada dva i oba prolaze mutaciju. To nije naše
pravilo: kod sa slajda GA str. 18 vraća dva potomka, a predavanje EVO str. 18 kaže „za svaki par
(h1, h2) proizvesti dva potomka”. Veličinu populacije ne čuva to što se vraćaju dva potomka, nego
petlja u `nova_generacija`, koja dodaje potomke dok ih ne bude tačno 100.

</details>

## 4. Rezultati

**4.1. Zašto zadatak 1 za svaki `seed` daje isti put, osim za `seed = 1`?**

<details><summary>Odgovor</summary>

To je očekivano. Pokretanja 2–10 našla su isti najkraći put (336,42), samo prikazan od drugog
grada ili u suprotnom smeru. Seed 1 je zaglavio u lokalnom optimumu od 372,69. Razlika je kod
istočnih gradova: seed 1 ide `6 → 2 → 10 → 5 → 11 → 1`, a optimum `6 → 11 → 5 → 10 → 2 → 1`.
Zato vežba traži 10 pokretanja i najbolji i prosečan rezultat.

</details>

## 5. Kod

**5.1. Šta je funkcija `fitnes`?**

<details><summary>Odgovor</summary>

`fitnes` je funkcija dobrote. Ime je sa slajda (GA str. 13), od engleskog „fitness”. U zadatku 1
vraća f = 1 / D: `fitnes(hromozom, gradovi)`.

</details>

**5.2. Šta je `geni` i da li je to domen?**

<details><summary>Odgovor</summary>

U zadatku 1 je `geni = list(gradovi.keys())`, odnosno `[1, 2, 3, …, 15]`: spisak svih gradova
redom kojim su upisani u rečnik `gradovi`. Od njega `slucajna_jedinka` pravi slučajne redoslede:
`random.sample(geni, len(geni))`.

Skoro je domen: to su sve vrednosti koje gen može da ima. Ali kod permutacije je svaka od njih u
hromozomu tačno jednom, pa je hromozom samo drugačiji redosled iste liste. U celobrojnom kodiranju
(zadatak 5) domen je `boje = (0, 1, 2)`, i tu se vrednosti u hromozomu ponavljaju.

</details>

**5.3. Kako radi `rulet_selekcija` u kodu?**

<details><summary>Odgovor</summary>

Funkcija poređa dobrote jednu za drugom na duži od 0 do zbira svih dobrota, izvuče slučajnu tačku
`r` na toj duži i vrati jedinku u čijem je parčetu `r`. Jedinka sa većom dobrotom ima duže parče,
pa i veću šansu.

```python
def rulet_selekcija(populacija, fitnesi):
    ukupno = sum(fitnesi)                  # dužina cele duži (točka)
    if ukupno == 0:                        # svi imaju dobrotu 0
        return random.choice(populacija)   # pa se bira bilo ko

    r = random.uniform(0, ukupno)          # slučajna tačka na duži
    zbir = 0.0
    for jedinka, f in zip(populacija, fitnesi):
        zbir += f                          # kraj parčeta ove jedinke
        if zbir >= r:                      # r je u njenom parčetu
            return jedinka
    return populacija[-1]                  # zaštita od greške zaokruživanja
```

Primer sa EVO str. 35: dobrote A = 3, B = 1 i C = 2 daju parčiće 0–3, 3–4 i 4–6. Za `r` = 3,5 zbir
posle A je 3, što je manje od `r`, a posle B je 4 ≥ `r`, pa funkcija vraća B.

</details>

**5.4. Zašto zadatak 2 zove `rulet_selekcija` ako bira roditelje rangiranjem?**

<details><summary>Odgovor</summary>

Izbor rangiranjem je isti točak kao rulet, samo su parčići srazmerni rangu (1–100), a ne dobroti.
Predavanje kaže „pri izboru roditelja se ne gleda dobrota već rang” (EVO str. 34). Zato zadatak 2
zove istu funkciju sa slajda, ali joj umesto dobrota šalje rangove: `rulet_selekcija(populacija,
rangovi)`. To je naša odluka, zapisana u [genetski.md](pravila/genetski.md#operatori), da se ne
piše nova funkcija za isti točak.

</details>

**5.5. Gde je rekombinacija u kodu?**

<details><summary>Odgovor</summary>

Rekombinacija su funkcije `ukrstanje_*`, a poziva ih `kreiranje_potomaka` samo kad je
`random.random() < verovatnoca_ukrstanja`:

- zadatak 1: `ukrstanje_jedna_tacka` u `zadatak01_putujuci_trgovac_rulet.py`;
- zadatak 2: `ukrstanje_dve_tacke` sa pomoćnom funkcijom `dopuna` u
  `zadatak02_putujuci_trgovac_rangiranje.py`.

Ostali zadaci imaju `ukrstanje_jedna_tacka`, `ukrstanje_dve_tacke` ili `ukrstanje_tri_tacke`, po
tekstu zadatka.

</details>
