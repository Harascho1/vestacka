# Skriptica – lab vežba 6 (genetski algoritmi)

Kratak sažetak odgovora iz [pitanja_lab6.md](pitanja_lab6.md), za brzo ponavljanje pred odbranu.
Primeri su iz zadatka 1 (putujući trgovac, 15 gradova). PDF za štampu, napravljen od ovog fajla:
[docs/crafted/skriptica_lab6.pdf](../docs/crafted/skriptica_lab6.pdf).

---

## Algoritam (GA str. 2)

1. Napravi slučajnu populaciju od n hromozoma.
2. Izračunaj dobrotu svakog hromozoma.
3. Izaberi dva roditelja prema dobroti (veća dobrota, veća šansa).
4. Od roditelja napravi dva potomka (rekombinacija), pa ih malo slučajno promeni (mutacija).
5. Ponavljaj korake 3 i 4 dok nova populacija nema n hromozoma, pa njom zameni staru.
6. Ponavljaj od koraka 2 dok se ne ispuni uslov za kraj, pa vrati najbolje rešenje.

**Glavna fora:** bolja rešenja češće postaju roditelji, pa se njihovi delovi kombinuju i malo
menjaju. Algoritam je **stohastički** (koristi slučajne brojeve), pa ne garantuje optimum, a isti
`seed` daje isti rezultat.

## Pojmovi

| Pojam | Šta je | Zadatak 1 |
|---|---|---|
| Hromozom | jedno moguće rešenje; ne mora biti ispravno ni dobro | jedan zatvoren put kroz 15 gradova |
| `geni` | sve vrednosti koje gen može da ima (skoro domen) | `[1, 2, …, 15]`, svaki tačno jednom |
| Populacija | n mogućih rešenja koja algoritam drži u isto vreme | 100 puteva |
| Generacija 0 | slučajna početna populacija (`random.sample`) | dužine oko 1000 |
| Dobrota (`fitnes`) | koliko je rešenje dobro; veća je bolja | f = 1 / D |
| Generacija | jedan prolaz petlje, uvek tačno n hromozoma | 300 generacija |

Kod permutacije je hromozom samo drugačiji redosled liste `geni`. U celobrojnom kodiranju
(zadatak 5, `boje = (0, 1, 2)`) vrednosti se u hromozomu ponavljaju.

## Brojevi za zadatak 1

| Šta | Koliko |
|---|---|
| Veličina populacije n | 100 |
| Broj generacija | 300 |
| Verovatnoća rekombinacije pr | 0,9 |
| Verovatnoća mutacije gena | 1/N = 1/15 |
| Zamena populacije | stabilno stanje, 20 najlošijih se menja, 80 preživi |
| Različitih hromozoma | 15! = 1 307 674 368 000 |
| Različitih puteva | 15! / (15 · 2) = 14! / 2 = 43 589 145 600 |
| Isprobanih hromozoma | 100 + 299 · 20 = 6 080 |
| Hromozoma na kraju | i dalje 100 |
| Pokretanja | program jednom, funkcija 10 puta (`seed` 1–10), ukupno 10 × 300 generacija |
| Rezultat | optimum 336,42 u 9 od 10; `seed = 1` zaglavi na 372,69 (lokalni optimum) |

Populacija nije 100 najboljih od svih rešenja, nego trenutnih 100: na početku slučajna, posle sve
bolja.

## Operatori

- **Izbor roditelja.**
  - Rulet: šansa je srazmerna dobroti, pa putevi slične dužine (340 i 350) imaju skoro istu šansu.
  - Rangiranje: šansa je srazmerna rangu (najlošiji 1, najbolji 100), pa najbolji uvek ima 100
    puta veću šansu od najlošijeg.
  - Roditelji se biraju iz cele populacije, iznova za svaki par. Isti hromozom može da bude u više
    parova, pa čak i oba roditelja u istom paru.
- **Rekombinacija (ukrštanje).** Dva roditelja daju dva potomka, sa verovatnoćom pr; inače su
  potomci kopije roditelja. Zadatak 1: geni prvog roditelja do tačke prelaska, a ostali redom iz
  drugog. Primer (GA str. 33): `14325` i `53241`, tačka posle 3. gena → `14352` i `53214`.
- **Mutacija.** Posle rekombinacije, svaki gen novog potomka mutira sa šansom 1/N, pa potomak u
  proseku dobije jednu mutaciju. Zadatak 1: zamena mesta dva grada, `14352` → `15342`. Unosi nešto
  novo, da rešenja ne zaglave u lokalnom optimumu. Elitne i preživele jedinke ne mutiraju.
- **Zamena populacije.** Određuje koliko starih rešenja preživi:
  - elitizam: E najboljih se prepiše bez izmene, ostalih 100 − E su potomci;
  - stabilno stanje: 20 najlošijih se zameni potomcima, 80 preživi;
  - zamena cele populacije: ne preživi nijedno.

Od zadatka do zadatka se menjaju svi operatori, a najviše kodiranje i dobrota, jer zavise od
problema.

## Elitizam i parovi

Par uvek daje 2 potomka (GA str. 18, EVO str. 18), pa treba (100 − E) / 2 parova, zaokruženo
naviše. Kad je 100 − E neparno, drugi potomak poslednjeg para se odbacuje.

| E | Potomaka | Parova | Odbačeno |
|---|---|---|---|
| 1 | 99 | 50 | 1 |
| 2 | 98 | 49 | 0 |
| 3 | 97 | 49 | 1 |
| 4 | 96 | 48 | 0 |

Veličinu populacije čuva `nova_generacija` (GA str. 19): `if len(nova) < len(populacija):
nova.append(potomak)`.

## Kod: gde je šta

| Korak | Funkcija |
|---|---|
| Petlja kroz generacije | `putujuci_trgovac_rulet`: `for generacija in range(broj_generacija)` |
| Početna populacija | `pocetna_populacija`, `slucajna_jedinka`: `random.sample(geni, len(geni))` |
| Dobrota | `fitnes(hromozom, gradovi)`, vraća 1 / D |
| Izbor roditelja | `rulet_selekcija(populacija, fitnesi)` |
| Rangiranje (zadatak 2) | `rangovi = rangiranje(fitnesi)`, pa `rulet_selekcija(populacija, rangovi)` |
| Dva potomka | `kreiranje_potomaka`, vraća `potomak1, potomak2` |
| Rekombinacija | `ukrstanje_jedna_tacka` (zad. 1), `ukrstanje_dve_tacke` i `dopuna` (zad. 2) |
| Kada rekombinacija | u `kreiranje_potomaka`, ako je `random.random() < verovatnoca_ukrstanja` |
| Mutacija | `mutacija(hromozom, verovatnoca_mutacije)` |
| Nova generacija | `nova_generacija` |

**Rulet u kodu:** dobrote se poređaju na duž od 0 do njihovog zbira, `r = random.uniform(0,
ukupno)` izvuče tačku, a funkcija vrati prvu jedinku čiji zbir dobrota dostigne `r`. Primer
(EVO str. 35): A = 3, B = 1, C = 2 daju parčiće 0–3, 3–4 i 4–6; za `r` = 3,5 vraća B.

Rangiranje koristi isti točak, samo su parčići rangovi umesto dobrota, pa se ne piše nova funkcija
(odluka, [genetski.md](pravila/genetski.md#operatori)).
