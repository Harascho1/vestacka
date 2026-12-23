# Lab 6 – pojmovi genetskog algoritma po zadacima

Za svaki zadatak iz [lab 6](../docs/refs/lab/Laboratorijska_vezba_6.pdf): šta je u njemu gen, hromozom,
dobrota i ostali pojmovi genetskog algoritma, sa primerom. Kako radi sam algoritam:
[pravila/genetski.md](pravila/genetski.md). Rešenja: [pregled_resenja.md](pregled_resenja.md#lab-6--genetski-algoritmi-fitnes-rulet_selekcija-nova_generacija).
Pitanja i odgovori o pojmovima: [pitanja_lab6.md](pitanja_lab6.md).

Primeri hromozoma su prve dve jedinke početne populacije sa `seed = 1`, napravljene funkcijom
`pocetna_populacija` iz rešenja. Dobrota i potomci su izračunati funkcijama iz rešenja. Tačke
prelaska i gene koji mutiraju algoritam bira slučajno, a ovde su izabrani ručno, da primer bude
pregledan. „Rezultat” je iz 10 pokretanja (`seed` 1–10).

Isto u svim zadacima:

- **Hromozom je jedno moguće rešenje** zadatka. Ne mora da bude ispravno ni dobro, a koliko je
  dobro kaže dobrota ([genetski.md](pravila/genetski.md#kodiranje)).
- **Izbor roditelja.** Rulet: verovatnoća izbora je srazmerna dobroti. Rangiranje: jedinke se
  poređaju po dobroti i dobiju rangove 1..n (najlošija 1), pa je verovatnoća srazmerna rangu.
- **Zamena populacije.** Elitizam E = 2: dve najbolje jedinke prelaze u novu generaciju, ostalo
  su potomci. Zamena cele populacije: nova generacija su samo potomci. Stabilno stanje: 20
  najlošijih se izbacuje, roditelji se biraju među ostalima, a 20 potomaka ulazi na njihovo mesto.
- **Rekombinacija** se radi sa verovatnoćom pr, a inače su potomci kopije roditelja. Kod
  permutacije potomak zadržava gene prvog roditelja na delu hromozoma, a ostala mesta popunjava
  genima koji fale, redom kojim su u drugom roditelju. Zato je svaki gen u potomku tačno jednom.
- **Uslov za kraj** je broj generacija. Rezultat je najbolja jedinka iz svih generacija.

## Zadatak 1 – putujući trgovac, rulet

| Pojam | U zadatku 1 | Primer |
|---|---|---|
| Gen | jedan grad (1–15) | `7` |
| Hromozom | redosled obilaska svih 15 gradova; povratak u prvi grad se podrazumeva | `3 10 13 2 5 12 8 9 4 6 7 14 1 11 15` |
| Populacija | 100 slučajnih redosleda | — |
| Dobrota | f = 1 / D, D je dužina zatvorenog puta; kraći put ima veću dobrotu | primer gore: D = 1036,26, f ≈ 0,00097; najbolji put: D = 336,42, f ≈ 0,00297 |
| Izbor roditelja | rulet | kraći put dobija veće parče točka |
| Rekombinacija | pr = 90%, jedna tačka: gradovi prvog roditelja do tačke, pa gradovi koji fale, redom iz drugog | drugi roditelj `15 14 7 13 10 1 8 5 6 2 9 11 12 4 3`, tačka posle 5. gena → `3 10 13 2 5` + `15 14 7 1 8 6 9 11 12 4` |
| Mutacija | svaki grad sa verovatnoćom 1/15 menja mesto sa nekim drugim | zamenjeni 10 i 4: `3 4 13 2 5 12 8 9 10 6 7 14 1 11 15` |
| Zamena populacije | stabilno stanje, 20 od 100 | 80 najkraćih puteva ostaje |
| Uslov za kraj | 300 generacija | — |
| Rezultat | najkraći zatvoren put | 336,42 (optimum), nađen u 9 od 10 pokretanja |

## Zadatak 2 – putujući trgovac, rangiranje

| Pojam | U zadatku 2 | Primer |
|---|---|---|
| Gen | jedan grad (1–15) | `7` |
| Hromozom | redosled obilaska svih 15 gradova, kao u zadatku 1 | `3 10 13 2 5 12 8 9 4 6 7 14 1 11 15` |
| Populacija | 100 slučajnih redosleda | — |
| Dobrota | f = 1 / D, kao u zadatku 1 | D = 1036,26, f ≈ 0,00097 |
| Izbor roditelja | rangiranje | najkraći put ima rang 100, najduži rang 1 |
| Rekombinacija | pr = 100%, dve tačke: potomak zadržava početak i kraj prvog roditelja, a sredinu popunjava gradovima koji fale, redom iz drugog | drugi roditelj `15 14 7 13 10 1 8 5 6 2 9 11 12 4 3`, tačke posle 4. i 9. gena → `3 10 13 2` + `8 5 9 12 4` + `6 7 14 1 11 15` |
| Mutacija | zamena mesta dva grada, verovatnoća 1/15 po genu | kao u zadatku 1 |
| Zamena populacije | elitizam, E = 2 | dva najkraća puta prelaze u novu generaciju |
| Uslov za kraj | 300 generacija | — |
| Rezultat | najkraći zatvoren put | 336,42 (optimum) u svih 10 pokretanja |

## Zadatak 3 – kurir

| Pojam | U zadatku 3 | Primer |
|---|---|---|
| Gen | jedan grad (2–15); skladište (grad 1) nije u hromozomu | `7` |
| Hromozom | redosled obilaska 14 gradova; grad 1 se dodaje na početak, a povratka nema | `4 11 3 6 13 9 10 5 7 8 14 2 12 15`, put je `1 4 11 … 15` |
| Populacija | 100 slučajnih redosleda | — |
| Dobrota | f = 1 / D², D je dužina puta od skladišta do poslednjeg grada | D = 974,68, f ≈ 0,0000011; najbolji put: D = 290,33, f ≈ 0,0000119 |
| Izbor roditelja | rulet | — |
| Rekombinacija | pr = 80%, tri tačke: potomak zadržava 1. i 3. deo prvog roditelja, a 2. i 4. deo popunjava gradovima koji fale, redom iz drugog | drugi roditelj `15 8 14 11 2 9 6 7 3 10 12 13 5 4`, tačke posle 3., 7. i 10. gena → `4 11 3` + `15 14 2 9` + `5 7 8` + `6 10 12 13` |
| Mutacija | zamena mesta dva grada, verovatnoća 1/14 po genu | — |
| Zamena populacije | elitizam, E = 2 | — |
| Uslov za kraj | 300 generacija | — |
| Rezultat | najkraći put bez povratka | 290,33 (optimum), nađen u 5 od 10 pokretanja; prosek 313,60 |

## Zadatak 4 – 12 dama

| Pojam | U zadatku 4 | Primer |
|---|---|---|
| Gen | kolona dame u jednoj vrsti (1–12); i-ti gen je dama u i-toj vrsti | `3`: dama u 1. vrsti je u 3. koloni |
| Hromozom | permutacija kolona 1–12, pa se dame ne napadaju po vrstama ni kolonama | `3 10 2 5 11 4 7 6 9 1 12 8` |
| Populacija | 100 slučajnih permutacija | — |
| Dobrota | f = 1 / (1 + K), K je broj parova dama koje se napadaju po dijagonali | primer gore: K = 4, f = 0,2; rešenje: K = 0, f = 1 |
| Izbor roditelja | rangiranje | — |
| Rekombinacija | pr = 90%, dve tačke, kao u zadatku 2 | drugi roditelj `1 7 11 12 8 3 6 2 9 5 4 10`, tačke posle 4. i 8. gena → `3 10 2 5` + `7 11 6 4` + `9 1 12 8` |
| Mutacija | dve dame zamene kolone, verovatnoća 1/12 po genu | zamenjeni 1. i 6. gen: `4 10 2 5 11 3 7 6 9 1 12 8`, K = 5 |
| Zamena populacije | zamena cele populacije | najbolja jedinka može da se izgubi, pa se pamti posebno |
| Uslov za kraj | 200 generacija | — |
| Rezultat | raspored bez napada | K = 0 u svih 10 pokretanja, npr. `8 11 4 1 7 5 12 2 9 6 3 10` |

## Zadatak 5 – bojenje grafa

| Pojam | U zadatku 5 | Primer |
|---|---|---|
| Gen | boja jednog čvora: 0 crvena, 1 zelena, 2 plava; i-ti gen je boja čvora i | `2`: čvor je plav |
| Hromozom | boje svih 15 čvorova | `0 2 0 1 0 1 1 1 2 1 0 0 1 0 1` |
| Populacija | 100 slučajnih bojenja | — |
| Dobrota | f = 1 / (1 + K), K je broj grana čija oba čvora imaju istu boju | primer gore: K = 11, f ≈ 0,083; ispravno bojenje: K = 0, f = 1 |
| Izbor roditelja | rulet | — |
| Rekombinacija | pr = 90%, jedna tačka: početak od prvog roditelja, kraj od drugog | drugi roditelj `1 2 0 2 1 1 2 0 2 0 1 0 0 0 2`, tačka posle 7. gena → `0 2 0 1 0 1 1` + `0 2 0 1 0 0 0 2` |
| Mutacija | čvor sa verovatnoćom 1/15 dobija drugu boju | čvor 3 iz crvene u plavu: `0 2 2 1 0 1 1 1 2 1 0 0 1 0 1` |
| Zamena populacije | zamena cele populacije | — |
| Uslov za kraj | 200 generacija | — |
| Rezultat | bojenje bez grana iste boje | K = 0 u svih 10 pokretanja; čvor 15 nema grana, pa mu je boja proizvoljna |

## Zadatak 6 – minimum funkcije R(x, y)

| Pojam | U zadatku 6 | Primer |
|---|---|---|
| Gen | jedan bit | `1` |
| Hromozom | 32 bita: prvih 16 je x, drugih 16 je y; x = −5,12 + k · 10,24 / 65535, gde je k broj zapisan sa 16 bita | `0010111100101101` `1001000010100110` |
| Populacija | 100 slučajnih nizova bitova | — |
| Dobrota | f = 1 / (1 + R(x, y)); manje R daje veću dobrotu | primer gore: x = −3,2329, y = 0,666, R = 34,86, f ≈ 0,028 |
| Izbor roditelja | rangiranje | — |
| Rekombinacija | pr = 85%, dve tačke: sredina od drugog roditelja, početak i kraj od prvog | drugi roditelj `10011010010110111101011011010011`, tačke posle 10. i 20. bita → `0010111100` + `0110111101` + `000010100110` |
| Mutacija | svaki bit se invertuje sa verovatnoćom 1/32 | 1. bit: `0010…` → `1010…` |
| Zamena populacije | elitizam, E = 2 | — |
| Uslov za kraj | 300 generacija | — |
| Rezultat | najmanje R | R ≈ 0,0000024 u svih 10 pokretanja, npr. k = 32767 daje x ≈ −0,000078; x = 0 nije moguće zapisati sa 16 bita |

## Zadatak 7 – poslovi na mašinama

| Pojam | U zadatku 7 | Primer |
|---|---|---|
| Gen | mašina (1–4) na kojoj se radi jedan posao; i-ti gen je mašina posla i | `4`: posao radi mašina 4 |
| Hromozom | mašine za svih 20 poslova | `2 1 3 1 4 4 4 4 2 1 4 1 4 4 1 4 3 2 1 3` |
| Populacija | 100 slučajnih rasporeda | — |
| Dobrota | f = 1 / Tmax, Tmax je zbir trajanja na najopterećenijoj mašini | primer gore: mašine 78, 45, 51, 174, Tmax = 174, f ≈ 0,0057; najbolje: Tmax = 88, f ≈ 0,0114 |
| Izbor roditelja | rulet | — |
| Rekombinacija | pr = 80%, tri tačke: delovi prvog i drugog roditelja se smenjuju | drugi roditelj `1 1 1 1 4 2 4 1 2 4 4 2 3 2 2 4 3 1 4 1`, tačke posle 5., 10. i 15. gena → `2 1 3 1 4` + `2 4 1 2 4` + `4 1 4 4 1` + `4 3 1 4 1` |
| Mutacija | posao sa verovatnoćom 1/20 prelazi na drugu mašinu | posao 4 sa mašine 1 na mašinu 3 |
| Zamena populacije | zamena cele populacije | — |
| Uslov za kraj | 300 generacija | — |
| Rezultat | najmanje Tmax | 88 (8 pokretanja), 89 (2 pokretanja); raspored sa 87 postoji, ali nije nađen |

## Zadatak 8 – maksimalni presek grafa

| Pojam | U zadatku 8 | Primer |
|---|---|---|
| Gen | skup (0 ili 1) kom pripada jedan čvor; i-ti gen je čvor i | `1`: čvor je u skupu 1 |
| Hromozom | 16 bitova, po jedan za svaki čvor | `0010111100101101` |
| Populacija | 100 slučajnih podela | — |
| Dobrota | f = C / M, C je broj grana između dva skupa, a M = 32 | primer gore: C = 16, f = 0,5; najbolje: C = 27, f ≈ 0,84 |
| Izbor roditelja | rangiranje | — |
| Rekombinacija | pr = 70%, jedna tačka | drugi roditelj `1001000010100110`, tačka posle 8. gena → `00101111` + `10100110` |
| Mutacija | svaki bit se invertuje sa verovatnoćom 2/16 | čvor prelazi u drugi skup |
| Zamena populacije | stabilno stanje, 20 od 100 | — |
| Uslov za kraj | 200 generacija | — |
| Rezultat | najveći presek | 27 od 32 grane (optimum) u svih 10 pokretanja |

## Zadatak 9 – magični kvadrat

| Pojam | U zadatku 9 | Primer |
|---|---|---|
| Gen | broj u jednom polju matrice; polja se broje vrsta po vrsta | 5. gen je prvo polje 2. vrste |
| Hromozom | permutacija brojeva 1–16 | `5 10 14 13 2 16 12 8 9 4 6 7 15 1 11 3` |
| Populacija | 200 slučajnih permutacija | — |
| Dobrota | f = 1 / (1 + S), S je zbir odstupanja od 34 za 4 vrste, 4 kolone i 2 dijagonale | primer gore: S = 56, f ≈ 0,018; magični kvadrat: S = 0, f = 1 |
| Izbor roditelja | rangiranje | — |
| Rekombinacija | pr = 100%, dve tačke, kao u zadatku 2 | drugi roditelj `13 7 10 16 1 8 5 4 2 3 12 6 14 15 9 11`, tačke posle 5. i 11. gena → `5 10 14 13 2` + `16 8 4 12 6 9` + `7 15 1 11 3` |
| Mutacija | dva polja zamene brojeve, verovatnoća 1/16 po genu | — |
| Zamena populacije | stabilno stanje, 20 od 200 | — |
| Uslov za kraj | 500 generacija | — |
| Rezultat | magični kvadrat | nađen u 3 od 10 pokretanja; prosek S = 2,2 |

## Zadatak 10 – kašnjenje poslova

| Pojam | U zadatku 10 | Primer |
|---|---|---|
| Gen | jedan posao (1–12) | `3` |
| Hromozom | redosled izvršavanja svih 12 poslova | `3 10 2 5 11 4 7 6 9 1 12 8` |
| Populacija | 100 slučajnih redosleda | — |
| Dobrota | f = 1 / (1 + T), T je zbir kašnjenja; posao kasni ako se završi posle roka | primer gore: T = 143, f ≈ 0,0069; najbolje: T = 50, f ≈ 0,0196 |
| Izbor roditelja | rulet | — |
| Rekombinacija | pr = 90%, tri tačke, kao u zadatku 3 | drugi roditelj `1 7 11 12 8 3 6 2 9 5 4 10`, tačke posle 3., 6. i 9. gena → `3 10 2` + `1 11 12` + `7 6 9` + `8 5 4` |
| Mutacija | dva posla zamene mesta, verovatnoća 1/12 po genu | — |
| Zamena populacije | elitizam, E = 2 | — |
| Uslov za kraj | 200 generacija | — |
| Rezultat | najmanje ukupno kašnjenje | T = 50 (optimum) u svih 10 pokretanja, npr. `6 7 9 10 11 8 5 3 12 2 4 1` |
