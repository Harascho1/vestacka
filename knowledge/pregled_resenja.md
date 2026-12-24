# Pregled rešenja po lab vežbama

Kratak opis svakog fajla u `labs/` i `examples/`, da se rešenje lako nađe. Tekst zadatka je u zaglavlju
fajla, a tekstovi vežbi su u `docs/refs/lab/`. Pravila pisanja koda: [pravila/](pravila/README.md).

- **Lab 1:** funkcionalno programiranje u Pythonu, liste i rečnici (20 zadataka).
- **Lab 2:** nema rešenja u `labs/`. Tekst vežbe je u `docs/refs/lab/`.
- **Lab 3:** algoritmi traženja nad zadatim grafom (20 zadataka).
- **Lab 4:** traženje u prostoru stanja, gde stanja pravi operator `nova_stanja` (10 zadataka).
  Koriste se samo algoritmi sa heuristikom (A*, prvo-najbolji, planinarenje).
- **Lab 5:** CSP, backtracking kao izmena traženja po dubini, sa forward checking tehnikom i
  heuristikom MRV, Degree ili LCV (10 zadataka).
- **Lab 6:** genetski algoritmi, kao izmena koda sa slajdova GA za ranac (10 zadataka). Svaki
  fajl se pokreće 10 puta, sa `seed` od 1 do 10.
- **Lab 7:** neuronske mreže u PyTorch-u, kao izmena koda sa vežbi NM (2 zadatka, po 4 modela).
- `labs/vestackaFlesh/` su kopije četiri rešenja: lab 3 zadaci 1 i 7, lab 4 zadaci 1 i 7.
- **Računske vežbe:** kod sa slajdova PY1, PY2, AT1–AT3 i GA u `examples/`, pokrenut i
  proveren. Slajdovi CSP nemaju kod, pa je u `examples/csp/` naš kod koji ponavlja njihove
  primere. Isto je urađeno za ručne primere sa slajdova GA i predavanja EVO (`ga/`, `evo/`).
  To je polazni kod koji lab 3, lab 4 i projekat menjaju. Spisak je na kraju ovog fajla, a pravila
  za te fajlove u [pravila/opste.md](pravila/opste.md).

## Lab 1 – funkcionalni stil (jedna funkcija po zadatku)

| Zad. | Fajl | Šta radi | Alat |
|---|---|---|---|
| 1 | [zadatak01_parni.py](../labs/lab1/zadatak01_parni.py) | rečnik parnih i neparnih brojeva liste | `filter`, `lambda` |
| 2 | [zadatak02_numlista.py](../labs/lab1/zadatak02_numlista.py) | grupiše elemente liste po tipu | `type(x).__name__`, `dict.fromkeys` |
| 3 | [zadatak03_uredi.py](../labs/lab1/zadatak03_uredi.py) | prvih n uvećava, ostale umanjuje za vrednost | `map`, `lambda` |
| 4 | [zadatak04_zbir.py](../labs/lab1/zadatak04_zbir.py) | zbirovi susednih elemenata | `pairwise` |
| 5 | [zadatak05_brojel.py](../labs/lab1/zadatak05_brojel.py) | dužina svake podliste, -1 ako nije lista | `*args`, `isinstance` |
| 6 | [zadatak06_razlika.py](../labs/lab1/zadatak06_razlika.py) | elementi prve liste kojih nema u drugoj | comprehension |
| 7 | [zadatak07_saberi.py](../labs/lab1/zadatak07_saberi.py) | zbir elemenata svakog tuple-a | `map(sum, ...)`, `reduce` |
| 8 | [zadatak08_izmeni.py](../labs/lab1/zadatak08_izmeni.py) | kumulativna suma | `accumulate` |
| 9 | [zadatak09_prosek.py](../labs/lab1/zadatak09_prosek.py) | prosek svake podliste | comprehension |
| 10 | [zadatak10_izbroj.py](../labs/lab1/zadatak10_izbroj.py) | broj elemenata ugnježdene liste | rekurzija |
| 11 | [zadatak11_razlika.py](../labs/lab1/zadatak11_razlika.py) | razlike susednih elemenata | `zip`, `pairwise` |
| 12 | [zadatak12_presek.py](../labs/lab1/zadatak12_presek.py) | presek dve liste bez ponavljanja | `reduce` |
| 13 | [zadatak13_izmeni.py](../labs/lab1/zadatak13_izmeni.py) | parne pozicije +1, neparne −1 | isecanje liste |
| 14 | [zadatak14_unija.py](../labs/lab1/zadatak14_unija.py) | unija dve liste bez ponavljanja | `reduce` |
| 15 | [zadatak15_izdvoji.py](../labs/lab1/zadatak15_izdvoji.py) | n-ti element n-te podliste, 0 ako ga nema | `enumerate` |
| 16 | [zadatak16_brojanje.py](../labs/lab1/zadatak16_brojanje.py) | broj vrednosti rečnika po tipu | comprehension, `count` |
| 17 | [zadatak17_kreiraj.py](../labs/lab1/zadatak17_kreiraj.py) | parovi (i, (0 + … + i)²) | comprehension |
| 18 | [zadatak18_kreiraj.py](../labs/lab1/zadatak18_kreiraj.py) | razlike susednih podlisti | `zip` |
| 19 | [zadatak19_stepenuj.py](../labs/lab1/zadatak19_stepenuj.py) | uzastopno stepenovanje elemenata tuple-a | `reduce`, `operator.pow` |
| 20 | [zadatak20_boje.py](../labs/lab1/zadatak20_boje.py) | HEX boja u rečnik R, G, B | `int(..., 16)` |

## Lab 3 – traženje nad grafom

| Zad. | Fajl | Šta radi | Algoritam sa vežbi |
|---|---|---|---|
| 1 | [zadatak01_visina_stabla.py](../labs/lab3/zadatak01_visina_stabla.py) | visina stabla traženja | širina, red puteva |
| 2 | [zadatak02_broj_disjunktnih_puteva.py](../labs/lab3/zadatak02_broj_disjunktnih_puteva.py) | broj puteva bez zajedničkih čvorova | širina, ponavlja se sa zabranama |
| 3 | [zadatak03_udaljenosti.py](../labs/lab3/zadatak03_udaljenosti.py) | udaljenost svakog čvora od S | širina |
| 4 | [zadatak04_graf_sa_heuristikom.py](../labs/lab3/zadatak04_graf_sa_heuristikom.py) | pravi graf sa heuristikom (udaljenost do G) | širina iz cilja |
| 5 | [zadatak05_broj_podgrafova.py](../labs/lab3/zadatak05_broj_podgrafova.py) | broj komponenti povezanosti | širina |
| 6 | [zadatak06_stablo_trazenja.py](../labs/lab3/zadatak06_stablo_trazenja.py) | stablo traženja kao ugnježdeni rečnik | širina, red puteva |
| 7 | [zadatak07_graf_sa_heuristikom_dva_cilja.py](../labs/lab3/zadatak07_graf_sa_heuristikom_dva_cilja.py) | graf sa heuristikom za dva cilja | širina iz oba cilja |
| 8 | [zadatak08_bidirekciono_trazenje.py](../labs/lab3/zadatak08_bidirekciono_trazenje.py) | put traženjem sa oba kraja | dve širine naizmenično |
| 9 | [zadatak09_broj_cvorova_na_duzini.py](../labs/lab3/zadatak09_broj_cvorova_na_duzini.py) | čvorovi na putu tačno zadate dužine | širina, red puteva |
| 10 | [zadatak10_put_preko_cvora.py](../labs/lab3/zadatak10_put_preko_cvora.py) | najkraći put od start do end kroz via | širina, red puteva |
| 11 | [zadatak11_grane_za_izbacivanje.py](../labs/lab3/zadatak11_grane_za_izbacivanje.py) | grane čije izbacivanje čuva povezanost | širina |
| 12 | [zadatak12_putevi_zadate_duzine.py](../labs/lab3/zadatak12_putevi_zadate_duzine.py) | svi putevi zadate dužine | dubina, stek puteva |
| 13 | [zadatak13_grane_za_brisanje.py](../labs/lab3/zadatak13_grane_za_brisanje.py) | grane čijim brisanjem graf postaje acikličan | dubina, povratne grane |
| 14 | [zadatak14_jako_povezan.py](../labs/lab3/zadatak14_jako_povezan.py) | da li je usmereni graf jako povezan | dubina, `redni_broj`/`najmanji` |
| 15 | [zadatak15_ima_ojlerov_put.py](../labs/lab3/zadatak15_ima_ojlerov_put.py) | da li postoji Ojlerov put | širina i stepeni čvorova |
| 16 | [zadatak16_put_s_m_g.py](../labs/lab3/zadatak16_put_s_m_g.py) | put S → M → G bez ponavljanja čvora | širina, dva poziva |
| 17 | [zadatak17_tezinski_graf_sa_heuristikom.py](../labs/lab3/zadatak17_tezinski_graf_sa_heuristikom.py) | težinski graf sa heuristikom (cena do G) | red sa prioritetom iz cilja |
| 18 | [zadatak18_najudaljeniji_cvorovi.py](../labs/lab3/zadatak18_najudaljeniji_cvorovi.py) | čvorovi najudaljeniji od S | širina |
| 19 | [zadatak19_ciklus_preko_cvora.py](../labs/lab3/zadatak19_ciklus_preko_cvora.py) | ciklus iz S kroz M | širina, dva poziva |
| 20 | [zadatak20_tezinski_graf_sa_heuristikom_dva_cilja.py](../labs/lab3/zadatak20_tezinski_graf_sa_heuristikom_dva_cilja.py) | težinski graf sa heuristikom za dva cilja | red sa prioritetom iz oba cilja |

## Lab 4 – prostor stanja (`nova_stanja`, `cilj`, `h_function`)

| Zad. | Fajl | Problem | Algoritam sa vežbi |
|---|---|---|---|
| 1 | [zadatak01_master_mind.py](../labs/lab4/zadatak01_master_mind.py) | Master Mind: od početne do tražene kombinacije boja | A* |
| 2 | [zadatak02_pioni.py](../labs/lab4/zadatak02_pioni.py) | 8 piona u 8 različitih kolona | A* sa redom sa prioritetom |
| 3 | [zadatak03_pogadjanje_broja.py](../labs/lab4/zadatak03_pogadjanje_broja.py) | pogađanje dvanaestocifrenog broja po ciframa | planinarenje |
| 4 | [zadatak04_domine_u_krug.py](../labs/lab4/zadatak04_domine_u_krug.py) | 15 domina u zatvoren niz | planinarenje |
| 5 | [zadatak05_poredjaj_kuglice.py](../labs/lab4/zadatak05_poredjaj_kuglice.py) | grupisanje kuglica po boji zamenom susednih | prvo-najbolji |
| 6 | [zadatak06_najkraci_put.py](../labs/lab4/zadatak06_najkraci_put.py) | najkraći put na tabli N×N sa preprekama | A* |
| 7 | [zadatak07_popuni_tablu.py](../labs/lab4/zadatak07_popuni_tablu.py) | tabla 3×3, zbir vrsta i kolona 15 | prvo-najbolji |
| 8 | [zadatak08_zabe.py](../labs/lab4/zadatak08_zabe.py) | dve žabe na 8 lokvanja u krugu | A* |
| 9 | [zadatak09_slagalica.py](../labs/lab4/zadatak09_slagalica.py) | tabla 5×5 popunjena sa 5 figura | planinarenje |
| 10 | [zadatak10_domine_na_tabli.py](../labs/lab4/zadatak10_domine_na_tabli.py) | 10 domina na tabli 4×5 sa brojevima | planinarenje |

## Lab 5 – CSP (`suzi_domene`, `nova_stanja`, `cilj`)

Svaki zadatak menja `depth_first_search`: stanje je `(dodela, domeni)`, a forward checking
(`suzi_domene`) briše vrednosti koje se kose sa novom dodelom. Bojenje grafa i kraljice imaju
primere sa slajdova `[C1]` `[C2]`: isti graf, iste oznake (R, G, B; K1..K4, kolone 1..4) i isti
prikaz domena (`{-,G,B}`, `{-,-,3,4}`). Sudoku i magični kvadrat nemaju primer u materijalu, pa
su primeri naši, sa istim prikazom domena. Pravila: [pravila/pretraga/csp.md](pravila/pretraga/csp.md).

| Zad. | Fajl | Problem | Heuristika |
|---|---|---|---|
| 1 | [zadatak01_bojenje_grafa_mrv.py](../labs/lab5/zadatak01_bojenje_grafa_mrv.py) | graf sa slajdova: 1 = R, 2 = G, 3 = B, 5 = R, 4 = G, kao na slajdu | MRV |
| 2 | [zadatak02_bojenje_grafa_degree.py](../labs/lab5/zadatak02_bojenje_grafa_degree.py) | graf sa slajdova: 3 = R, 2 = G, 5 = B, 4 = G, 1 = B, kao na slajdu (kod boji 1 pre 4) | Degree |
| 3 | [zadatak03_bojenje_grafa_lcv.py](../labs/lab5/zadatak03_bojenje_grafa_lcv.py) | graf sa slajdova: 1 = R, 2 = G, 5 = R, 4 = G, 3 = B, kao na slajdu | LCV |
| 4 | [zadatak04_kraljice_mrv.py](../labs/lab5/zadatak04_kraljice_mrv.py) | 4 kraljice: (K1,K2,K3,K4)=(2,4,1,3), kao na slajdu | MRV |
| 5 | [zadatak05_kraljice_degree.py](../labs/lab5/zadatak05_kraljice_degree.py) | 4 kraljice: (2,4,1,3); graf ograničenja je potpun, pa je stepen svima isti | Degree |
| 6 | [zadatak06_kraljice_lcv.py](../labs/lab5/zadatak06_kraljice_lcv.py) | 4 kraljice: (2,4,1,3); slajd posle K1 = 1 bira K1 = 3 i dobija (3,1,4,2), a LCV tu ne razlikuje kolone | LCV |
| 7 | [zadatak07_sudoku_mrv.py](../labs/lab5/zadatak07_sudoku_mrv.py) | matrica 4×4, brojevi 1–4 različiti po vrstama i kolonama | MRV |
| 8 | [zadatak08_sudoku_lcv.py](../labs/lab5/zadatak08_sudoku_lcv.py) | matrica 4×4, brojevi 1–4 različiti po vrstama i kolonama | LCV |
| 9 | [zadatak09_magicni_kvadrat_degree.py](../labs/lab5/zadatak09_magicni_kvadrat_degree.py) | magični kvadrat 4×4, brojevi 1–16, zbir 34 | Degree |
| 10 | [zadatak10_magicni_kvadrat_mrv.py](../labs/lab5/zadatak10_magicni_kvadrat_mrv.py) | magični kvadrat 4×4, brojevi 1–16, zbir 34 | MRV |

## Lab 6 – genetski algoritmi (`fitnes`, `rulet_selekcija`, `nova_generacija`)

Svaki zadatak menja kod sa slajdova GA za ranac (str. 12–20): podaci i parametri idu kroz
argumente, glavna funkcija nosi ime problema i vraća najbolje rešenje do sada i istoriju dobrota.
`main` pokreće algoritam 10 puta (`seed` 1–10), ispisuje dobrote na svakih 20 generacija, pa
najbolji i prosečan rezultat. Pravila i odluke: [pravila/genetski.md](pravila/genetski.md).
Šta je u kom zadatku gen, hromozom, dobrota i ostali pojmovi, sa primerima:
[lab6_pojmovi.md](lab6_pojmovi.md). Pitanja i odgovori o genetskom algoritmu, sa poređenjima na
zadatku 1: [pitanja_lab6.md](pitanja_lab6.md), a ukratko u [skriptica_lab6.md](skriptica_lab6.md).

| Zad. | Fajl | Problem | Izbor, zamena, rekombinacija | Rezultat u 10 pokretanja |
|---|---|---|---|---|
| 1 | [zadatak01_putujuci_trgovac_rulet.py](../labs/lab6/zadatak01_putujuci_trgovac_rulet.py) | zatvoren put kroz 15 gradova | rulet, stabilno stanje, 1 tačka | najbolje 336,42 (optimum), prosek 340,05; optimum 9 od 10 |
| 2 | [zadatak02_putujuci_trgovac_rangiranje.py](../labs/lab6/zadatak02_putujuci_trgovac_rangiranje.py) | zatvoren put kroz 15 gradova | rangiranje, elitizam E = 2, 2 tačke | 336,42 u svih 10 |
| 3 | [zadatak03_kurir.py](../labs/lab6/zadatak03_kurir.py) | put iz grada 1 bez povratka, f = 1/D² | rulet, elitizam E = 2, 3 tačke | najbolje 290,33 (optimum), prosek 313,60; optimum 5 od 10 |
| 4 | [zadatak04_dame.py](../labs/lab6/zadatak04_dame.py) | 12 dama na tabli 12×12 | rangiranje, zamena cele populacije, 2 tačke | K = 0 u svih 10 |
| 5 | [zadatak05_bojenje_grafa.py](../labs/lab6/zadatak05_bojenje_grafa.py) | bojenje 15 čvorova sa 3 boje | rulet, zamena cele populacije, 1 tačka | K = 0 u svih 10 |
| 6 | [zadatak06_minimum_funkcije.py](../labs/lab6/zadatak06_minimum_funkcije.py) | minimum R(x, y), binarno 2 × 16 bita | rangiranje, elitizam E = 2, 2 tačke | R = 0,0000024 u svih 10, najmanje što 16 bita može (x = 0 nije u kodiranju) |
| 7 | [zadatak07_poslovi_na_masinama.py](../labs/lab6/zadatak07_poslovi_na_masinama.py) | 20 poslova na 4 mašine | rulet, zamena cele populacije, 3 tačke | najbolje Tmax = 88, prosek 88,2; optimum 87 postoji, ali nije nađen |
| 8 | [zadatak08_maksimalni_presek.py](../labs/lab6/zadatak08_maksimalni_presek.py) | maksimalni presek grafa sa 16 čvorova | rangiranje, stabilno stanje, 1 tačka, mutacija 2/N | 27 od 32 grane (optimum) u svih 10 |
| 9 | [zadatak09_magicni_kvadrat.py](../labs/lab6/zadatak09_magicni_kvadrat.py) | magični kvadrat 4×4, n = 200, 500 generacija | rangiranje, stabilno stanje, 2 tačke | S = 0 u 3 od 10, prosek S = 2,2 |
| 10 | [zadatak10_kasnjenje_poslova.py](../labs/lab6/zadatak10_kasnjenje_poslova.py) | redosled 12 poslova, ukupno kašnjenje | rulet, elitizam E = 2, 3 tačke | T = 50 (optimum) u svih 10 |

Optimumi su izračunati posebno (dinamičko programiranje za puteve i kašnjenje, pretraga svih
podela za presek i mašine) i nisu deo rešenja. Stabilno stanje menja 20 jedinki po generaciji
(odluka, [genetski.md](pravila/genetski.md#operatori)).

## Lab 7 – neuronske mreže (`Dataset`, `Model1`–`Model4`, `train`)

Oba zadatka obučavaju ista četiri modela 200 epoha, čuvaju model iz epohe sa najmanjom greškom na
validacionom skupu i proveravaju ga na test skupu. Pravila i odluke:
[pravila/neuronske_mreze.md](pravila/neuronske_mreze.md).

| Zad. | Fajl | Problem | Rezultat na test skupu (Model1, 2, 3, 4) |
|---|---|---|---|
| 1 | [zadatak01_klasifikacija.py](../labs/lab7/zadatak01_klasifikacija.py) | kardiovaskularne bolesti, `heart.csv` | tačnost 89,13%, 89,86%, 88,41%, **90,58%** |
| 2 | [zadatak02_regresija.py](../labs/lab7/zadatak02_regresija.py) | poeni na ispitu, `student.csv` | MSE 28,86, **22,35**, 24,03, 28,93 |

Razlike između modela su male: u zadatku 1 najbolji i najlošiji model razlikuju se za 3 osobe od
138. Sa drugom podelom podataka najbolji može da bude drugi model.

## Računske vežbe – kod sa slajdova (`examples/`)

Svaki fajl je primer sa jednog ili više slajdova, prenet red po red i pokrenut. Izmene u odnosu na
slajd (npr. `==` umesto `is`) navedene su u zaglavlju fajla kao `Napomena:`. Strane su u
[reference.md](reference.md), a pravila za ove fajlove u
[pravila/opste.md](pravila/opste.md#primeri-sa-vežbi-examples).

### AT1 – traženje nad grafom

| Primer | Fajl | Šta radi | Strane | Pravila |
|---|---|---|---|---|
| 1 | [primer01_breadth_first_search.py](../examples/at1/primer01_breadth_first_search.py) | širina, put A → J je `A C F J` | 9–12, 19 | [kostur.md](pravila/pretraga/kostur.md) |
| 2 | [primer02_depth_first_search.py](../examples/at1/primer02_depth_first_search.py) | dubina, put `A B E G J` | 24–27, 34 | [varijante.md](pravila/pretraga/varijante.md) |
| 3 | [primer03_hill_climbing_search.py](../examples/at1/primer03_hill_climbing_search.py) | planinarenje, put `A B E I J` | 41–44, 51 | [varijante.md](pravila/pretraga/varijante.md) |
| 4 | [primer04_best_first_search.py](../examples/at1/primer04_best_first_search.py) | prvo-najbolji, put `A C F J` | 56–59, 66 | [varijante.md](pravila/pretraga/varijante.md) |

### AT2 – A*

| Primer | Fajl | Šta radi | Strane | Pravila |
|---|---|---|---|---|
| 1 | [primer01_a_star.py](../examples/at2/primer01_a_star.py) | A* nad grafom, oba grafa sa slajdova; kod izjednačenja rezultat zavisi od pokretanja | 8–13, 22 | [a_star.md](pravila/pretraga/a_star.md) |
| 2 | [primer02_konj.py](../examples/at2/primer02_konj.py) | A* nad prostorom stanja: konj od (0, 3) do vrste 7 | 24–35 | [a_star.md](pravila/pretraga/a_star.md), [prostor_stanja.md](pravila/pretraga/prostor_stanja.md) |

Grananje i ograničavanje (AT2 str. 3) je samo opis algoritma, bez koda, pa nema primer.

### AT3 – Min-Max i α-β

| Primer | Fajl | Šta radi | Strane | Pravila |
|---|---|---|---|---|
| 1 | [primer01_minimax.py](../examples/at3/primer01_minimax.py) | Min-Max nad stablom, A ima vrednost 3 | 4–12, 71 | [min_max.md](pravila/pretraga/min_max.md) |
| 2 | [primer02_alfa_beta.py](../examples/at3/primer02_alfa_beta.py) | α-β nad istim stablom, obiđe 14 od 21 čvora | 73–77, 113–114 | [min_max.md](pravila/pretraga/min_max.md) |
| 3 | [primer03_iks_oks.py](../examples/at3/primer03_iks_oks.py) | iks-oks: Min-Max i α-β, računar igra obe strane | 116–131 | [min_max.md](pravila/pretraga/min_max.md) |

### CSP – bojenje grafa i 4 kraljice

Slajdovi nemaju Python kod, pa su ovo primeri sa slajdova napisani kao lab 5. Funkcija vraća
korake (svako stanje koje pretraga obradi), a main blok ih ispisuje kao tabelu sa slajda, sa
„FC: failure” za neuspeo korak. Pravila: [csp.md](pravila/pretraga/csp.md#primeri-sa-vežbi-examplescsp).

| Primer | Fajl | Šta radi | Strane |
|---|---|---|---|
| 1 | [primer01_bojenje_grafa_backtracking.py](../examples/csp/primer01_bojenje_grafa_backtracking.py) | backtracking bez forward checking-a, redom 1, 2, 5, 4, 3 | 4–14 |
| 2 | [primer02_bojenje_grafa_forward_checking.py](../examples/csp/primer02_bojenje_grafa_forward_checking.py) | forward checking, redom 1, 2, 5, 4, 3 | 15–20 |
| 3 | [primer03_bojenje_grafa_degree.py](../examples/csp/primer03_bojenje_grafa_degree.py) | forward checking i Degree | 21–25 |
| 4 | [primer04_bojenje_grafa_mrv.py](../examples/csp/primer04_bojenje_grafa_mrv.py) | forward checking i MRV | 26–30 |
| 5 | [primer05_bojenje_grafa_mrv_degree.py](../examples/csp/primer05_bojenje_grafa_mrv_degree.py) | forward checking, MRV, a kod izjednačenja Degree | 31–35 |
| 6 | [primer06_bojenje_grafa_lcv.py](../examples/csp/primer06_bojenje_grafa_lcv.py) | forward checking i LCV | 36–40 |
| 7 | [primer07_kraljice_mrv.py](../examples/csp/primer07_kraljice_mrv.py) | 4 kraljice, forward checking i MRV, sa oba neuspeha | 41–51 |
| 8 | [primer08_kraljice_lcv.py](../examples/csp/primer08_kraljice_lcv.py) | 4 kraljice, forward checking i LCV | 52–60 |

Gde se kod razlikuje od slajda:
- primeri 1 i 2: slajd za čvor 5 prvo bira B i vraća se, a kod ide redom R, G, B i ne vraća se;
- primeri 3 i 5: kod na kraju boji 1 pa 4, a slajd 4 pa 1;
- primer 8: posle K1 = 1 slajd uzima K1 = 3, a kod K1 = 2.

U primerima 1, 2, 3 i 5 boje su na kraju iste kao na slajdu. Primeri 4, 6 i 7 su isti kao
slajd, korak po korak. Detalji su u zaglavlju svakog fajla.

### GA – genetski algoritmi, primeri

Slajdovi imaju Python kod samo za ranac (primer 1). Ostali primeri su ručni primeri sa slajdova:
parove, maske i mutirane gene main blok zadaje kao na slajdu, a kod računa F, W ili D, rulet ili
rangove, potomke i novu populaciju. Pravila: [genetski.md](pravila/genetski.md#primeri-sa-vežbi-examplesga-i-examplesevo).

| Primer | Fajl | Šta radi | Strane |
|---|---|---|---|
| 1 | [primer01_ranac.py](../examples/ga/primer01_ranac.py) | kod sa slajdova: ranac sa 22 predmeta, elitizam, rulet, 1 tačka; vrednost 495 kao na slajdu | 12–21 |
| 2 | [primer02_ranac_elitizam.py](../examples/ga/primer02_ranac_elitizam.py) | jedna generacija: elitizam, rulet (14/58, …), maska 1111000, mutacija | 5–11 |
| 3 | [primer03_ranac_rangiranje.py](../examples/ga/primer03_ranac_rangiranje.py) | jedna generacija: rangiranje, dve tačke, zamena cele populacije | 23–28 |
| 4 | [primer04_putujuci_trgovac.py](../examples/ga/primer04_putujuci_trgovac.py) | trgovac: permutaciono kodiranje, rekombinacija sa jednom tačkom, mutacija zamenom | 29–35 |

Gde se kod razlikuje od slajda:
- primer 2: str. 6 piše W = 17 za 1100000, a tačno je 15 (str. 11 piše 15); pita na str. 8 ima
  22% i 15% za [4] i [3], a tačno je 20,7% i 15,5%;
- primer 3: drugi potomak drugog para je 0101101, a str. 26 piše 0100101, pa je jedinka 8
  0101001 (F = 14), a ne 0100001; maska je 1100011, jer na str. 26 jedinica znači gen iz drugog
  roditelja, a na str. 9 iz prvog;
- primer 4: D je dužina puta bez povratka, kao na slajdu; F sa str. 32 ne sledi iz D, pa kod
  računa F = 1/D.

### EVO – predavanje o genetskim algoritmima

Predavanje nema kod. Primeri ponavljaju primere operatora sa slajdova.

| Primer | Fajl | Šta radi | Strane |
|---|---|---|---|
| 1 | [primer01_rulet.py](../examples/evo/primer01_rulet.py) | rulet: dobrote 3, 1, 2 daju 50%, 17%, 33% | 35 |
| 2 | [primer02_ukrstanje.py](../examples/evo/primer02_ukrstanje.py) | maska ukrštanja: jedna i dve tačke, uniformno, pregled (i P2 koje slajd ne daje), permutaciono, vrednostima | 41–48 |
| 3 | [primer03_mutacija.py](../examples/evo/primer03_mutacija.py) | mutacija: binarno, permutaciono (zamena 2 i 7), vrednostima | 51–54 |

### PY1 – Python osnove

| Primer | Fajl | Šta radi | Strane |
|---|---|---|---|
| 1 | [primer01_funkcije.py](../examples/py1/primer01_funkcije.py) | `def`, podrazumevani i imenovani argumenti | 37 |
| 2 | [primer02_args_kwargs.py](../examples/py1/primer02_args_kwargs.py) | `*args` i `**kwargs` | 38–39 |
| 3 | [primer03_stampa.py](../examples/py1/primer03_stampa.py) | štampa elemente liste | 40 |
| 4 | [primer04_proizvod.py](../examples/py1/primer04_proizvod.py) | proizvod dva uneta broja, `input` i `int` | 41 |

### PY2 – funkcionalno programiranje

| Primer | Fajl | Šta radi | Strane | Pravila |
|---|---|---|---|---|
| 1 | [primer01_faktorijel.py](../examples/py2/primer01_faktorijel.py) | rekurzija glave i repna rekurzija | 4–5 | [funkcionalni_stil.md](pravila/funkcionalni_stil.md) `[F5]` |
| 2 | [primer02_monad.py](../examples/py2/primer02_monad.py) | čista funkcija, posledica, `unit` i `bind` | 9–13 | [funkcionalni_stil.md](pravila/funkcionalni_stil.md) `[F2]` `[F3]` |
| 3 | [primer03_memoizacija.py](../examples/py2/primer03_memoizacija.py) | Fibonači sa memoizacijom i bez nje | 15–16 | [funkcionalni_stil.md](pravila/funkcionalni_stil.md) `[F2]` |
| 4 | [primer04_generator.py](../examples/py2/primer04_generator.py) | generator sa `yield`, `next` | 17–18 | `[T3]` |
| 5 | [primer05_curry.py](../examples/py2/primer05_curry.py) | curry i uncurry lambda izrazima | 29–30 | `[T1]` |
| 6 | [primer06_curry_dekorator.py](../examples/py2/primer06_curry_dekorator.py) | opšta `curry` i `@curry` | 33–36 | [dunder.md](dunder.md) (`__code__`) |
| 7 | [primer07_compose.py](../examples/py2/primer07_compose.py) | kompozicija funkcija | 37–38 | `[T1]` |
| 8 | [primer08_cache.py](../examples/py2/primer08_cache.py) | `functools.cache` i `lru_cache` | 47–48 | `[T5]` |
| 9 | [primer09_partial.py](../examples/py2/primer09_partial.py) | `functools.partial` | 49 | `[T5]` |
| 10 | [primer10_tail_recursive.py](../examples/py2/primer10_tail_recursive.py) | `@tail_recursive` i `tail_call` (pip `tail-recursive`) | 40–41 | `[I2]` `[F5]` |
| 11 | [primer11_fibonacci_lenjo.py](../examples/py2/primer11_fibonacci_lenjo.py) | beskonačan niz Fibonačijevih brojeva, `islice` | 61 | [itertools.md](itertools.md) |
| 12 | [primer12_match.py](../examples/py2/primer12_match.py) | `match` i `case` | 66–68 | `[V1]` |

Ostali kod u PY2 (lambda, `min`/`max`, `sorted`, `zip`, `map`, `filter`, `reduce`, `operator`,
`itertools`, comprehensions, `re`) su kratki isečci iz konzole (`>>>`) bez funkcije, pa nisu
posebni fajlovi. Opisani su u [reference.md](reference.md) (`[T1]`–`[T9]`) i
[itertools.md](itertools.md), a koriste se u rešenjima lab 1.
