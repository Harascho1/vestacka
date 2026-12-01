# Pregled rešenja po lab vežbama

Kratak opis svakog fajla u `examples/`, da se rešenje lako nađe. Tekst zadatka je u zaglavlju
fajla, a tekstovi vežbi su u `docs/lab/`. Pravila pisanja koda: [pravila/](pravila/README.md).

- **Lab 1:** funkcionalno programiranje u Pythonu, liste i rečnici (20 zadataka).
- **Lab 2:** nema rešenja u `examples/`, a ni teksta vežbe u `docs/lab/`.
- **Lab 3:** algoritmi traženja nad zadatim grafom (20 zadataka).
- **Lab 4:** traženje u prostoru stanja, gde stanja pravi operator `nova_stanja` (10 zadataka).
  Koriste se samo algoritmi sa heuristikom (A*, prvo-najbolji, planinarenje).
- `examples/vestackaFlesh/` (i `vestackaFlesh.zip`) su kopije četiri rešenja: lab 3 zadaci 1 i 7,
  lab 4 zadaci 1 i 7.

## Lab 1 – funkcionalni stil (jedna funkcija po zadatku)

| Zad. | Fajl | Šta radi | Alat |
|---|---|---|---|
| 1 | [zadatak01_parni.py](../examples/lab1/zadatak01_parni.py) | rečnik parnih i neparnih brojeva liste | `filter`, `lambda` |
| 2 | [zadatak02_numlista.py](../examples/lab1/zadatak02_numlista.py) | grupiše elemente liste po tipu | `type(x).__name__`, `dict.fromkeys` |
| 3 | [zadatak03_uredi.py](../examples/lab1/zadatak03_uredi.py) | prvih n uvećava, ostale umanjuje za vrednost | `map`, `lambda` |
| 4 | [zadatak04_zbir.py](../examples/lab1/zadatak04_zbir.py) | zbirovi susednih elemenata | `pairwise` |
| 5 | [zadatak05_brojel.py](../examples/lab1/zadatak05_brojel.py) | dužina svake podliste, -1 ako nije lista | `*args`, `isinstance` |
| 6 | [zadatak06_razlika.py](../examples/lab1/zadatak06_razlika.py) | elementi prve liste kojih nema u drugoj | comprehension |
| 7 | [zadatak07_saberi.py](../examples/lab1/zadatak07_saberi.py) | zbir elemenata svakog tuple-a | `map(sum, ...)`, `reduce` |
| 8 | [zadatak08_izmeni.py](../examples/lab1/zadatak08_izmeni.py) | kumulativna suma | `accumulate` |
| 9 | [zadatak09_prosek.py](../examples/lab1/zadatak09_prosek.py) | prosek svake podliste | comprehension |
| 10 | [zadatak10_izbroj.py](../examples/lab1/zadatak10_izbroj.py) | broj elemenata ugnježdene liste | rekurzija |
| 11 | [zadatak11_razlika.py](../examples/lab1/zadatak11_razlika.py) | razlike susednih elemenata | `zip`, `pairwise` |
| 12 | [zadatak12_presek.py](../examples/lab1/zadatak12_presek.py) | presek dve liste bez ponavljanja | `reduce` |
| 13 | [zadatak13_izmeni.py](../examples/lab1/zadatak13_izmeni.py) | parne pozicije +1, neparne −1 | isecanje liste |
| 14 | [zadatak14_unija.py](../examples/lab1/zadatak14_unija.py) | unija dve liste bez ponavljanja | `reduce` |
| 15 | [zadatak15_izdvoji.py](../examples/lab1/zadatak15_izdvoji.py) | n-ti element n-te podliste, 0 ako ga nema | `enumerate` |
| 16 | [zadatak16_brojanje.py](../examples/lab1/zadatak16_brojanje.py) | broj vrednosti rečnika po tipu | comprehension, `count` |
| 17 | [zadatak17_kreiraj.py](../examples/lab1/zadatak17_kreiraj.py) | parovi (i, (0 + … + i)²) | comprehension |
| 18 | [zadatak18_kreiraj.py](../examples/lab1/zadatak18_kreiraj.py) | razlike susednih podlisti | `zip` |
| 19 | [zadatak19_stepenuj.py](../examples/lab1/zadatak19_stepenuj.py) | uzastopno stepenovanje elemenata tuple-a | `reduce`, `operator.pow` |
| 20 | [zadatak20_boje.py](../examples/lab1/zadatak20_boje.py) | HEX boja u rečnik R, G, B | `int(..., 16)` |

## Lab 3 – traženje nad grafom

| Zad. | Fajl | Šta radi | Algoritam sa vežbi |
|---|---|---|---|
| 1 | [zadatak01_visina_stabla.py](../examples/lab3/zadatak01_visina_stabla.py) | visina stabla traženja | širina, red puteva |
| 2 | [zadatak02_broj_disjunktnih_puteva.py](../examples/lab3/zadatak02_broj_disjunktnih_puteva.py) | broj puteva bez zajedničkih čvorova | širina, ponavlja se sa zabranama |
| 3 | [zadatak03_udaljenosti.py](../examples/lab3/zadatak03_udaljenosti.py) | udaljenost svakog čvora od S | širina |
| 4 | [zadatak04_graf_sa_heuristikom.py](../examples/lab3/zadatak04_graf_sa_heuristikom.py) | pravi graf sa heuristikom (udaljenost do G) | širina iz cilja |
| 5 | [zadatak05_broj_podgrafova.py](../examples/lab3/zadatak05_broj_podgrafova.py) | broj komponenti povezanosti | širina |
| 6 | [zadatak06_stablo_trazenja.py](../examples/lab3/zadatak06_stablo_trazenja.py) | stablo traženja kao ugnježdeni rečnik | širina, red puteva |
| 7 | [zadatak07_graf_sa_heuristikom_dva_cilja.py](../examples/lab3/zadatak07_graf_sa_heuristikom_dva_cilja.py) | graf sa heuristikom za dva cilja | širina iz oba cilja |
| 8 | [zadatak08_bidirekciono_trazenje.py](../examples/lab3/zadatak08_bidirekciono_trazenje.py) | put traženjem sa oba kraja | dve širine naizmenično |
| 9 | [zadatak09_broj_cvorova_na_duzini.py](../examples/lab3/zadatak09_broj_cvorova_na_duzini.py) | čvorovi na putu tačno zadate dužine | širina, red puteva |
| 10 | [zadatak10_put_preko_cvora.py](../examples/lab3/zadatak10_put_preko_cvora.py) | najkraći put od start do end kroz via | širina, red puteva |
| 11 | [zadatak11_grane_za_izbacivanje.py](../examples/lab3/zadatak11_grane_za_izbacivanje.py) | grane čije izbacivanje čuva povezanost | širina |
| 12 | [zadatak12_putevi_zadate_duzine.py](../examples/lab3/zadatak12_putevi_zadate_duzine.py) | svi putevi zadate dužine | dubina, stek puteva |
| 13 | [zadatak13_grane_za_brisanje.py](../examples/lab3/zadatak13_grane_za_brisanje.py) | grane čijim brisanjem graf postaje acikličan | dubina, povratne grane |
| 14 | [zadatak14_jako_povezan.py](../examples/lab3/zadatak14_jako_povezan.py) | da li je usmereni graf jako povezan | dubina, `redni_broj`/`najmanji` |
| 15 | [zadatak15_ima_ojlerov_put.py](../examples/lab3/zadatak15_ima_ojlerov_put.py) | da li postoji Ojlerov put | širina i stepeni čvorova |
| 16 | [zadatak16_put_s_m_g.py](../examples/lab3/zadatak16_put_s_m_g.py) | put S → M → G bez ponavljanja čvora | širina, dva poziva |
| 17 | [zadatak17_tezinski_graf_sa_heuristikom.py](../examples/lab3/zadatak17_tezinski_graf_sa_heuristikom.py) | težinski graf sa heuristikom (cena do G) | red sa prioritetom iz cilja |
| 18 | [zadatak18_najudaljeniji_cvorovi.py](../examples/lab3/zadatak18_najudaljeniji_cvorovi.py) | čvorovi najudaljeniji od S | širina |
| 19 | [zadatak19_ciklus_preko_cvora.py](../examples/lab3/zadatak19_ciklus_preko_cvora.py) | ciklus iz S kroz M | širina, dva poziva |
| 20 | [zadatak20_tezinski_graf_sa_heuristikom_dva_cilja.py](../examples/lab3/zadatak20_tezinski_graf_sa_heuristikom_dva_cilja.py) | težinski graf sa heuristikom za dva cilja | red sa prioritetom iz oba cilja |

## Lab 4 – prostor stanja (`nova_stanja`, `cilj`, `h_function`)

| Zad. | Fajl | Problem | Algoritam sa vežbi |
|---|---|---|---|
| 1 | [zadatak01_master_mind.py](../examples/lab4/zadatak01_master_mind.py) | Master Mind: od početne do tražene kombinacije boja | A* |
| 2 | [zadatak02_pioni.py](../examples/lab4/zadatak02_pioni.py) | 8 piona u 8 različitih kolona | A* sa redom sa prioritetom |
| 3 | [zadatak03_pogadjanje_broja.py](../examples/lab4/zadatak03_pogadjanje_broja.py) | pogađanje dvanaestocifrenog broja po ciframa | planinarenje |
| 4 | [zadatak04_domine_u_krug.py](../examples/lab4/zadatak04_domine_u_krug.py) | 15 domina u zatvoren niz | planinarenje |
| 5 | [zadatak05_poredjaj_kuglice.py](../examples/lab4/zadatak05_poredjaj_kuglice.py) | grupisanje kuglica po boji zamenom susednih | prvo-najbolji |
| 6 | [zadatak06_najkraci_put.py](../examples/lab4/zadatak06_najkraci_put.py) | najkraći put na tabli N×N sa preprekama | A* |
| 7 | [zadatak07_popuni_tablu.py](../examples/lab4/zadatak07_popuni_tablu.py) | tabla 3×3, zbir vrsta i kolona 15 | prvo-najbolji |
| 8 | [zadatak08_zabe.py](../examples/lab4/zadatak08_zabe.py) | dve žabe na 8 lokvanja u krugu | A* |
| 9 | [zadatak09_slagalica.py](../examples/lab4/zadatak09_slagalica.py) | tabla 5×5 popunjena sa 5 figura | planinarenje |
| 10 | [zadatak10_domine_na_tabli.py](../examples/lab4/zadatak10_domine_na_tabli.py) | 10 domina na tabli 4×5 sa brojevima | planinarenje |
