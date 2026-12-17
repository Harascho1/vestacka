# Genetski algoritmi (lab 6)

Tekst lab 6 traži genetski algoritam „prema koracima sa predavanja”: početna populacija, dobrota,
izbor roditelja, rekombinacija, mutacija, zamena populacije i uslov za kraj. Izbor roditelja,
rekombinacija, mutacija i zamena populacije su posebne funkcije, a gotove biblioteke za genetske
algoritme (DEAP, PyGAD) se ne koriste `[L6]`. Slajdovi računskih vežbi (GA) imaju Python kod za
problem punjenja ranca `[G1]`, a predavanje (EVO) definiše kodiranja i operatore `[G2]`. Rešenja su
u `examples/lab6/`, a spisak u [pregled_resenja.md](../pregled_resenja.md). Pojmovi (gen, hromozom,
dobrota, operatori) za svaki zadatak, sa primerima: [lab6_pojmovi.md](../lab6_pojmovi.md). Pitanja i
odgovori za odbranu: [pitanja_lab6.md](../pitanja_lab6.md).

## Kod sa vežbi (GA str. 12–20)

Rešenje je izmena koda sa slajdova, kao što je lab 3 izmena `breadth_first_search`. Imena funkcija
i promenljivih sa slajda se ne menjaju ([imena.md](imena.md#genetski-algoritmi-ga)):

| Funkcija sa slajda | Korak | Strana |
|---|---|---|
| `slucajna_jedinka()`, `pocetna_populacija(velicina)` | početna populacija | 14 |
| `fitnes(hromozom)` | dobrota | 13 |
| `rulet_selekcija(populacija, fitnesi)` | izbor roditelja | 15 |
| `ukrstanje_jedna_tacka(roditelj1, roditelj2)` | rekombinacija | 16 |
| `mutacija(hromozom)` | mutacija | 16 |
| `elitizam(populacija, fitnesi)` | zamena populacije | 17 |
| `kreiranje_potomaka(populacija, fitnesi)` | dva roditelja daju dva potomka | 18 |
| `nova_generacija(populacija, fitnesi)` | nova populacija | 19 |
| `genetski_algoritam()` | petlja po generacijama, uslov za kraj | 20 |

Kod sa slajda je u [primer01_ranac.py](../../examples/vezbe/ga/primer01_ranac.py), red po red, i
daje isti rezultat kao slajd 21 (vrednost 495).

## Šta se menja u rešenjima

1. **Podaci i parametri idu kroz argumente** `[F1]`. Slajd ima konstante modula (`PREDMETI`,
   `N`, `VEROVATNOCA_MUTACIJE`, `BROJ_ELITNIH`, `SEED`). U rešenju podaci problema (gradovi,
   grane, trajanja) dolaze iz `main` bloka, a parametri iz zadatka su argumenti sa podrazumevanom
   vrednošću: `def putujuci_trgovac_rulet(gradovi, seed, velicina_populacije=100,
   broj_generacija=300, verovatnoca_ukrstanja=0.9, broj_zamenjenih=20)`. Imena argumenata su
   imena konstanti sa slajda, malim slovima. Verovatnoća mutacije se računa u glavnoj funkciji
   (`1 / len(geni)`) i prosleđuje dalje.
2. **`random.seed(seed)` na početku glavne funkcije**, kao na slajdu 20, ali `seed` je argument.
   Generator slučajnih brojeva je jedino stanje van funkcije koje genetski algoritam menja (odluka:
   algoritam je stohastički, a sa istim `seed`-om funkcija uvek vraća isti rezultat). Ostale
   funkcije zovu `random.random()`, `random.randint()`, `random.uniform()` i `random.choice()`
   kao slajd. `random.sample()` nije na slajdu, a koristi se za slučajnu permutaciju i za više
   različitih tačaka prelaska (odluka).
3. **Najbolje rešenje do sada.** Slajd na kraju uzima najbolje iz poslednje populacije
   (`najbolje_dopustivo`). Tekst vežbe traži „najbolje pronađeno rešenje”, a bez elitizma se
   najbolja jedinka može izgubiti. Zato petlja u svakoj generaciji pamti najbolju jedinku
   (`najbolje_resenje`, `najbolji_fitnes`).
4. **Ispis je u `main` bloku** `[F3]`. Glavna funkcija vraća `(najbolje_resenje, najbolji_fitnes,
   istorija)`, gde je `istorija` lista `(generacija, najbolja dobrota, prosečna dobrota)` za svaku
   generaciju. `istorija_u_tekst(istorija, korak=20)` od nje pravi tekst za generacije 0, 20, 40,
   … i poslednju, kao slajd 22.
5. **Glavna funkcija nosi ime problema**, kao u lab 5: `putujuci_trgovac_rulet`, `dame`,
   `magicni_kvadrat`. Telo je `genetski_algoritam` sa slajda.
6. **Greška sa slajda 18 se ne prepisuje:** `potomak1 = mutacija(p1),` sa zarezom pravi tuple.
7. Uslov za kraj je broj generacija, kao na slajdu 20. Nema ranijeg prekida kad se nađe optimum.

## Kodiranje

**Hromozom je isto što i jedno moguće rešenje problema**: ceo put, ceo raspored dama, ceo
raspored poslova. Moguće rešenje ne mora da bude ispravno ni dobro (dame mogu da se napadaju,
kvadrat ne mora da bude magičan), a dobrota kaže koliko je blizu cilja. Populacija je skup takvih
rešenja, a odgovor algoritma je najbolje od njih.

Hromozom je lista, kao na slajdu (GA str. 14), a kopija je `h[:]`.

| Kodiranje | Početna jedinka | Zadaci |
|---|---|---|
| binarno | `[random.randint(0, 1) for _ in range(n)]` (GA str. 14) | 6, 8 |
| celobrojno | `[random.randint(0, 2) for _ in range(n)]`, odnosno vrednosti iz zadatka | 5, 7 |
| permutaciono | `random.sample(geni, len(geni))` | 1, 2, 3, 4, 9, 10 |

## Operatori

| Operator | Kako se piše | Izvor |
|---|---|---|
| rulet selekcija | `rulet_selekcija` sa slajda | GA str. 8, 15; EVO str. 34–35 |
| rangiranje | `rangiranje(fitnesi)` vraća rangove 1..n (najlošiji ima rang 1), a roditelj se bira sa `rulet_selekcija(populacija, rangovi)`: rulet nad rangovima umesto nad dobrotama. Rangovi se računaju jednom po generaciji, u `nova_generacija`. | GA str. 25; EVO str. 34 |
| elitizam | `elitizam(populacija, fitnesi, broj_elitnih)` sa slajda, a `nova_generacija` počinje od elitnih jedinki | GA str. 7, 17; EVO str. 37 |
| zamena cele populacije | `nova_generacija` počinje od `nova = list()` | GA str. 23 |
| stabilno stanje | izbacuje se `broj_zamenjenih` najlošijih, roditelji se biraju među preostalim, a potomci zauzimaju izbačena mesta | EVO str. 36 |
| jedna tačka, binarno i celobrojno | `ukrstanje_jedna_tacka` sa slajda, sa `len(roditelj1)` umesto `N` | GA str. 9, 16; EVO str. 39–41 |
| dve tačke | `prva, druga = sorted(random.sample(range(1, len(roditelj1)), 2))`, pa `roditelj1[:prva] + roditelj2[prva:druga] + roditelj1[druga:]` | GA str. 26; EVO str. 42–43 |
| tri tačke | isto, sa tri tačke; delovi se smenjuju | odluka (uopštenje dve tačke) |
| jedna tačka, permutaciono | geni prvog roditelja do tačke, pa geni koji fale, redom iz drugog roditelja | GA str. 33; EVO str. 47 |
| dve i tri tačke, permutaciono | `dopuna`: geni prvog roditelja ostaju gde bi ih binarna verzija uzela iz prvog roditelja, a ostala mesta se popunjavaju, s leva na desno, genima koji fale, redom iz drugog roditelja | odluka (uopštenje EVO str. 47) |
| mutacija, binarno | `1 - g` sa verovatnoćom `verovatnoca_mutacije` po genu | GA str. 16; EVO str. 51 |
| mutacija, celobrojno | nova vrednost iz domena, različita od stare: `random.choice([v for v in vrednosti if v != g])` | odluka (EVO str. 54 menja vrednost gena) |
| mutacija, permutaciono | gen sa verovatnoćom `verovatnoca_mutacije` menja mesto sa slučajno izabranim drugim genom, pa hromozom ostaje permutacija | GA str. 34; EVO str. 53 |

- **Stabilno stanje menja 20 jedinki po generaciji** (`broj_zamenjenih=20`). Tekst vežbe ne kaže
  koliko, a predavanje kaže da novu generaciju „u velikoj meri” čine najbolje jedinke prethodne
  (EVO str. 36). Odluka: na zadatku 1 je probano 2, 10, 20 i 50. Sa 2 jedinke nijedno od 10
  pokretanja ne nađe optimum (najbolja dužina 451,19), a sa 20 ga nađe 9 od 10 (336,42). I u
  zadatku 9 (n = 200) menja se 20 jedinki: magični kvadrat se nađe 3 od 10 puta, a sa 40 samo
  jednom.
- Slajd 26 i predavanje (EVO str. 43) daju potomke dve tačke obrnutim redom. Redosled dva potomka
  ne menja algoritam.
- Rekombinacija se radi sa verovatnoćom `verovatnoca_ukrstanja`, a inače su potomci kopije
  roditelja (`r1[:]`, `r2[:]`), kao na slajdu 18.

## Funkcije koje se ne menjaju

- `mutacija` i ukrštanje vraćaju nove liste. Argumenti se ne menjaju `[F2]`. Permutaciona
  mutacija menja lokalnu kopiju `potomak = hromozom[:]`, što je dozvoljeno
  ([funkcionalni_stil.md](funkcionalni_stil.md#argumenti-se-ne-menjaju-f2)).
- `nova.append(potomak)` u `nova_generacija` menja lokalnu listu, kao na slajdu 19.
- `sorted(range(len(populacija)), key=lambda i: fitnesi[i], reverse=True)` je poredak sa slajda
  17. Ne piše se `sort`.

## Zaglavlje i main blok

- Zaglavlje počinje redom `"""Lab vežba 6 – Zadatak N: naslov`. Posle opisa zadatka navodi
  kodiranje, dobrotu, izbor roditelja, zamenu populacije, rekombinaciju, mutaciju i parametre, sa
  stranom u GA ili EVO. Odluka koju tekst zadatka ne propisuje (broj zamenjenih jedinki,
  rekombinacija sa više tačaka za permutaciju) se navodi kao `Napomena:`.
- `main` blok pokreće algoritam 10 puta, sa `seed` od 1 do 10. Za svako pokretanje ispisuje
  istoriju na svakih 20 generacija, najbolje rešenje, dobrotu i kriterijum (dužinu puta, broj
  napada, ...). Na kraju ispisuje najbolji i prosečan kriterijum u 10 pokretanja `[L6]`.
- Nema komentara sa očekivanim rezultatom ([opste.md](opste.md#fajl-rešenja)).

## Biblioteke

- `random` (`import random`): koristi ga kod sa slajdova (GA str. 14–20).
- `math` (`import math`): samo u zadatku 6, za `math.cos` i `math.pi` iz formule zadatka. Materijal
  ga ne pominje (odluka). Euklidsko rastojanje se piše bez njega: `(dx ** 2 + dy ** 2) ** 0.5`.
- DEAP, PyGAD i druge biblioteke za genetske algoritme se ne koriste `[L6]`.

## Primeri sa vežbi (`examples/vezbe/ga/` i `examples/vezbe/evo/`)

- [primer01_ranac.py](../../examples/vezbe/ga/primer01_ranac.py) je kod sa slajdova GA str. 12–20,
  red po red, sa konstantama modula kao na slajdu. `Napomena:` u zaglavlju kaže zašto se tako ne
  piše u rešenjima.
- Ostali primeri ponavljaju primere koje slajdovi rešavaju ručno (GA str. 5–11, 23–28, 29–35) i
  primere operatora iz predavanja (EVO). Slajd bira parove, tačke prelaska i mutirane gene
  slučajno, pa ih primer dobija kao ulaz iz `main` bloka i ponavlja korake bez slučajnosti.
  Greške u brojevima na slajdu se navode kao `Napomena:`.
