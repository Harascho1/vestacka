# Projekat – izveštaj faze I (sadržaj ODT-a)

Ovaj fajl prenosi sadržaj izveštaja
[`projekat/Borba_za_teritoriju_Faza_I.odt`](../../projekat/Borba_za_teritoriju_Faza_I.odt), da ga ne
bi trebalo otvarati. Kad se ODT izmeni, izmeniti i ovaj fajl.

ODT menja samo Luka, u LibreOffice-u. Agent ga nikad ne menja ručno (ni raspakivanjem i izmenom
XML-a, ni skriptom). Kad izmena koda promeni nešto što izveštaj opisuje, agent Luki navede šta u
ODT-u treba izmeniti i upiše to u „Razlike između izveštaja i koda” na kraju ovog fajla.

- Stanje ODT-a: poslednja izmena 30.11.2026., 5 strana, 3 slike, oko 880 reči, bez tabela.
- Izveštaj opisuje kod [`projekat/borba_za_teritoriju.py`](../../projekat/borba_za_teritoriju.py) u obliku
  za predaju faze I (rok 3.12.2026.).
- Pravila igre i zadaci faza: [UPUTSTVO.md](UPUTSTVO.md).

## Naslov i tim

- Naslov: **Borba za teritoriju – Faza I: Formulacija problema**.
- Tim: **Sindikat Token Potrošača**.
- U dokumentu nema imena članova tima ni njihovih zaduženja.

## 1. Šta radimo u Fazi I

- struktura stanja igre;
- funkcija za početno stanje;
- funkcija za proveru kraja igre;
- funkcija za dozvoljene poteze;
- interfejs: unos N i K, izbor ko igra prvi, prikaz table, unos poteza sa proverom ispravnosti.

## 2. Formulacija problema

### Stanje

- Tabla N×N (N od 2 do 30), paleta od K boja (K od 2 do 15).
- Svako polje ima boju (0..K-1) i vlasnika: `0` = neutralno, `1` = P1, `2` = P2.
- Pamti se igrač na potezu.
- Region igrača su sva polja čiji je on vlasnik. Sva ta polja imaju istu boju, poslednju izabranu.
- Zapis stanja je JSON, isti kao u PDF-u projekta (str. 25):

```json
{
  "palette": {"0": "#E96F50", "1": "#F4CA58", "2": "#A7D36A", "3": "#9671C4"},
  "board": [
    [[1, 1], [2, 0], [3, 0]],
    [[2, 0], [3, 0], [2, 2]],
    [[1, 0], [0, 0], [2, 2]]
  ],
  "current_player": 1
}
```

  - `palette`: id boje → HEX vrednost;
  - `board`: matrica N×N, polje je `[boja, vlasnik]`;
  - `current_player`: igrač na potezu (1 ili 2).

### Početno stanje

- Svako polje dobija nasumičnu boju iz palete.
- P1 je vlasnik polja gore-levo `(0,0)`, P2 polja dole-desno `(N-1,N-1)`.
- Ostala polja su neutralna i zadržavaju početne boje. Tabla na početku nije prazna, već je
  određena nasumičnim bojama.
- Na početku se bira ko igra prvi: čovek ili računar, P1 ili P2.
- Slike 1 i 2 (vidi „Slike”).

### Ciljno stanje (kraj igre)

- Pobeda: protivnički region nema nijedno polje.
- Ako igrač na potezu nema dozvoljen potez, pobeđuje igrač sa većim regionom.
- Slika 3, sa potpisom „Izvor: postavka projekta, Borba za teritoriju, Veštačka inteligencija,
  Elektronski fakultet, Univerzitet u Nišu”.
- Navedena dva primera ciljnog stanja:
  1. igrač izborom boje protivničkog regiona preuzima sva njegova polja;
  2. igrač na potezu nema dozvoljen potez, pa pobeđuje veći region.

### Prelazi između stanja (potezi)

Potez je izbor boje `c` koja postoji na okvirima regiona (na neutralnom polju koje se graniči sa
regionom), ili boje protivničkog regiona ako se regioni dodiruju.

- Region igrača menja boju u `c`.
- Region osvaja sva neutralna polja boje `c` povezana sa njim (samo horizontalno i vertikalno).
  Osvajanje traje dok ima novih povezanih polja te boje.
- Ako se regioni dodiruju i `c` je trenutna boja protivnika, igrač preuzima ceo protivnički region.

### Ograničenja prelaza (dozvoljen potez)

Boja `c` je dozvoljena ako važi jedno od dva:

- `c` postoji na neutralnom polju koje se graniči (gore, dole, levo, desno) sa regionom igrača.
  Tada region raste za bar jedno polje.
- `c` je trenutna boja protivničkog regiona i regioni se dodiruju. Tada igrač preuzima ceo
  protivnički region.

Sve ostale boje nisu dozvoljene.

### Procena stanja (za Fazu III, okvirno)

- Pobedničko stanje ima najveću ocenu, izgubljeno najmanju.
- Ostalo (razlika u veličini regiona, mogućnost preuzimanja protivnika) ostaje za Fazu III.

### Veličina problema

- Faktor grananja je najviše K.
- Dubina partije je ograničena brojem polja (N²), a u praksi je mnogo manja.

## 3. Funkcije (kod je u `borba_za_teritoriju.py`)

| Funkcija | Opis u izveštaju |
|---|---|
| `ucitaj_paletu(k)` | Vraća paletu od k boja (id → HEX). Uzima prvih k boja iz privremene palete u kodu, kasnije će čitati zvaničnu. |
| `napravi_pocetno_stanje(n, k, prvi_igrac)` | Tabla N×N sa nasumičnom bojom na svakom polju. P1 dobija `(0,0)`, P2 `(N-1,N-1)`, ostala su neutralna. Upisuje ko je prvi na potezu. |
| `u_granicama(n, poz)` | Da li je polje unutar table. |
| `susedi(n, poz)` | Susedna polja: gore, dole, levo, desno, bez dijagonala. |
| `region(stanje, igrac)` | Pozicije svih polja regiona igrača. |
| `boja_regiona(stanje, igrac)` | Trenutna boja regiona igrača. |
| `velicina_regiona(stanje, igrac)` | Broj polja regiona. |
| `protivnik(igrac)` | Vraća drugog igrača. |
| `dozvoljeni_potezi(stanje, igrac)` | Boje neutralnih polja uz region i boja protivnika ako se regioni dodiruju. Isti skup poteza se kasnije koristi za sledbenike u Min-Max-u. |
| `kraj_igre(stanje)` | Ako neki igrač nema nijedno polje, pobeđuje drugi. Ako igrač na potezu nema dozvoljen potez, pobeđuje veći region. Vraća par `(kraj, pobednik)`. |
| `validan_potez(stanje, igrac, boja)` | Da li je boja u skupu dozvoljenih. |
| `main()` | Pokreće grafički interfejs. |

`IgraGUI` (tkinter): unos parametara, izbor prvog igrača, prikaz table i unos poteza. Klik na boju
proverava da li je potez ispravan, a primena poteza dolazi u Fazi II.

| Metoda | Opis u izveštaju |
|---|---|
| `_ekran_parametara()` | Unos N (2–30) i K (2–15), ko je prvi na potezu (P1 ili P2) i da li je prvi igrač čovek ili računar. |
| `_start()` | Proverava unos, pravi početno stanje i prelazi na ekran igre. |
| `_ekran_igre()` | Pravi tablu, paletu i „statusne linije”. |
| `_osvezi()` | Ponovo crta stanje i ažurira status. Na kraju igre ispisuje pobednika. |
| `_crtaj_tablu()` | Obojena polja, crne (P1) i bele (P2) tačkice za regione i oznake P1/P2 na početnim poljima. |
| `_crtaj_paletu()` | Crta paletu. Boje koje igrač na potezu ne sme da izabere imaju X. |
| `_klik_paleta(event)` | Unos poteza: klik na boju se proverava sa `validan_potez`, igrač dobija poruku da li je potez ispravan. |

## Slike

1. **Ekran parametara** (snimak programa): naslov „Borba za teritoriju”, polja N (2-30) = 10 i
   K (2-15) = 8, „Prvi na potezu: P1 (crni) / P2 (beli)”, „Prvi igrač je: Čovek / Računar”,
   dugme Start.
2. **Početno stanje 10×10, 8 boja** (snimak programa): status „Na potezu: P1 (čovek) | Region
   P1: 1 P2: 1”, crni krug „P1” gore-levo, beli krug „P2” dole-desno, ispod paleta od 8 boja u
   kojoj su nedozvoljene boje precrtane (dozvoljena je samo plava), dugme „Nova igra”.
3. **Kraj igre** (slika iz PDF-a projekta, str. 19, nije snimak našeg programa): skoro cela tabla
   je zelena sa crnim tačkicama, P1 je preuzeo region P2. Na polju dole-desno je i dalje beli krug
   „P2”.

## Razlike između izveštaja i koda (stanje 12.12.2026.)

- Izveštaj u odeljku 3 kaže da je sav kod u `borba_za_teritoriju.py`. Od faze II su logika igre
  (sve funkcije iz tabele osim `main()`) i konstante `NEUTRALNO`, `P1`, `P2` i `PALETA` u
  [`igra.py`](../../projekat/igra.py), a u `borba_za_teritoriju.py` su samo `IgraGUI` i `main()`.
  Imena, argumenti i ponašanje su isti. Izveštaj faze I je tačan za kod koji je tada predat, a novu
  podelu opisuje izveštaj faze II.
- Izveštaj opisuje GUI iz faze I. U fazi II `_klik_paleta` stvarno odigrava potez, a na ekranu
  parametara je umesto „Prvi igrač je: Čovek / Računar” izbor „Režim” sa tri opcije (slika 1 u
  izveštaju prikazuje stari ekran). Nove su metode `_postavi_racunar`, `_ucitaj` i `_sacuvaj` i
  dugmad „Učitaj igru” i „Sačuvaj”. I ovo opisuje izveštaj faze II.
- Ciljno stanje je prikazano slikom iz PDF-a, a ne snimkom programa. Program u fazi I može da
  prikaže samo početno stanje, jer se potezi ne primenjuju.
