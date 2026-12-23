# Projekat I (2026) – Borba za teritoriju (Territory Duel): uputstvo

Ovaj fajl prenosi sadržaj dva izvora, da ih ne bi trebalo ponovo čitati:

- snimak sa sajta predmeta:
  [`docs/refs/projekat/rokovi_projekat_2026.png`](../../docs/refs/projekat/rokovi_projekat_2026.png) (ciljevi i rokovi),
- tekst projekta:
  [`docs/refs/projekat/VI Projekat 2026 - Borba za teritoriju.pdf`](../../docs/refs/projekat/VI%20Projekat%202026%20-%20Borba%20za%20teritoriju.pdf).
  Brojevi u zagradama (str. N) su strane tog PDF-a.

Kod i izveštaji za predaju su u [`projekat/`](../../projekat/). Spisak svih fajlova projekta:
[README.md](README.md).

## Cilj projekta (sajt)

Demonstracija znanja iz oblasti:

1. formulacija problema,
2. implementacija algoritama za traženje u Pythonu,
3. implementacija procene stanja u Pythonu.

## Rokovi za faze (sajt)

| Faza | Šta se predaje | Rok |
|---|---|---|
| I | Formulacija problema i implementacija interfejsa | **3.12.2026.** |
| II | Implementacija operatora promene stanja | **14.12.2026.** |
| III | Implementacija Min-Max algoritma za traženje sa alfa-beta odsecanjem i procene stanja (heuristike) | **04.01.2027.** |

PDF (str. 6) za fazu I navodi rok 30.11.2026, a sajt 3.12.2026. Ovde je uzet rok sa sajta.

Rezultat svake faze je izveštaj: dokument sa obrazloženjem rešenja i datoteka (datoteke) sa kodom (str. 6).

## Osnovne informacije (str. 2–5)

- Jezik: Python. Tim: 3 člana. Projekat je objavljen 16.11.2026.
- Projekat je obavezan i nosi najviše 20% konačne ocene. Minimum je 5 poena. Poeni zavise od
  kvaliteta rešenja i od aktivnosti i zalaganja studenta.
- Ako se projekat ne preda u roku, sledeća prilika je tek sa sledećom generacijom, na novu temu.
- Posle predaje sledi turnir, planiran za sredinu januara. Prva tri mesta dobijaju 5, 3 i 2
  dodatna boda (računaju se kao bodovi za angažovanje u semestru).
- Kod ili rešenje preuzeto sa weba, iz knjiga ili radova sme da se koristi samo uz navedenu referencu.
  Ne prepisivati od drugih timova i ne davati drugima svoj rad. Svaki član tima mora imati zaduženje.

## Pravila igre (str. 8–14)

- Tabla je kvadrat stranice N (N = 2 do 30). Broj boja je K (K = 2 do 15).
- Na početku svako polje dobija nasumičnu boju iz liste od K boja.
- Igraju dva igrača: P1 (crni) počinje u gornjem levom uglu, P2 (beli) u donjem desnom.
- Region igrača čine početno polje i sva polja koja je igrač osvojio.
- Potez je izbor jedne boje. Igrači biraju naizmenično.
  - Igrač osvaja sva neosvojena polja izabrane boje koja su povezana sa njegovim regionom.
  - Posle poteza sva polja njegovog regiona dobijaju izabranu boju.
- Dozvoljene su samo boje kojima region raste za bar jedno polje.
- Dodirivanje regiona ne završava igru. Ako se regioni dodiruju, izbor trenutne boje protivničkog
  regiona osvaja ceo protivnički region.
- Susedno polje je samo horizontalno ili vertikalno, ne dijagonalno.
- Kraj igre:
  - pobeđuje igrač koji preuzme sva polja protivničkog regiona;
  - ako igrač nema dozvoljen potez, pobeđuje igrač sa većim regionom.
- Vlasništvo polja se prikazuje crnim (P1) ili belim (P2) tačkicama.

## Faza I – formulacija problema i interfejs (rok 3.12.2026.) (str. 15–21)

- [x] Struktura podataka za stanje igre. Za svako polje: boja i vlasnik (neutralno, P1 ili P2).
- [x] Funkcija za početno stanje: za zadate N i K napraviti tablu N×N i svakom polju nasumično
      dodeliti boju.
- [x] Funkcija za proveru kraja igre: da li je jedan igrač preuzeo sva polja protivnika ili nema
      dozvoljen potez. Ako nema dozvoljen potez, pobednik je igrač sa većim regionom.
- [x] Funkcija za dozvoljene poteze: samo boje kojima igrač na potezu osvaja bar jedno novo polje
      ili preuzima protivnički region.
- [x] Izbor ko igra prvi: čovek ili računar.
- [x] Izbor koji igrač igra prvi: P1 ili P2.
- [x] Unos početnih parametara: N (2–30) i K (2–15).
- [x] Prikaz proizvoljnog stanja: boje neutralnih polja, boje regiona igrača i crne ili bele
      tačkice koje označavaju pripadnost regionu.
- [x] Unos poteza (potez je izbor boje) i provera da li je unos ispravan.

Urađeno: kod [`projekat/igra.py`](../../projekat/igra.py) (logika) i
[`projekat/borba_za_teritoriju.py`](../../projekat/borba_za_teritoriju.py) (GUI), izveštaj
[`projekat/Borba_za_teritoriju_Faza_I.odt`](../../projekat/Borba_za_teritoriju_Faza_I.odt)
(sadržaj izveštaja: [izvestaj_faza_i.md](izvestaj_faza_i.md)).

U ovoj fazi **nije** potreban kompletan operator promene stanja ni odigravanje poteza (to je faza II).

Primeri prikaza u PDF-u: početno stanje 10×10 sa 8 boja (str. 17), stanje u toku igre (str. 18),
kraj igre (str. 19), unos poteza pre i posle izbora boje (str. 20–21).

## Faza II – operator promene stanja (rok 14.12.2026.) (str. 22–25)

Plan izrade: [plan_faza_ii_iii.md](plan_faza_ii_iii.md), zadaci 1–5.

- [x] Funkcija za proveru valjanosti poteza na osnovu stanja igre i izabrane boje
      (`validan_potez` iz faze I).
- [x] Funkcija koja menja stanje posle izbora boje (`odigraj_potez` u `igra.py`):
  - osvaja sva povezana neutralna polja izabrane boje i menja boju svih polja regiona igrača;
  - ako se regioni dodiruju i izabrana je trenutna boja protivnika, preuzima polja protivnika i
    proglašava pobednika.
- [x] Partija između dva čoveka (ne čovek protiv računara):
  - unos N i K, nasumična tabla i početni regioni;
  - ponavljanje unosa dok se ne izabere dozvoljena boja;
  - primena poteza i prikaz novog stanja posle svakog poteza;
  - provera kraja igre (protivnički region osvojen ili nema dozvoljenog poteza, tada pobeđuje veći region).
- [x] Za svaku dozvoljenu boju napraviti naredno stanje igre, treba za fazu III
      (`sledeca_stanja` u `igra.py`).
- [x] Čuvanje trenutnog stanja u datoteku i učitavanje sačuvanog stanja (`cuvanje.py`):
  - sačuvati dimenzije table, broj boja i paletu, raspored boja na tabli, osvojena polja oba
    igrača i igrača koji je sledeći na potezu;
  - omogućiti nastavak igre od sačuvanog trenutka;
  - proveriti ispravnost učitanih podataka.

Format datoteke je JSON (str. 25):

```json
{
    "palette": {
        "0": "#E96F50",
        "1": "#F4CA58",
        "2": "#A7D36A",
        "3": "#9671C4"
    },
    "board": [
        [[1, 1], [2, 0], [3, 0]],
        [[2, 0], [3, 0], [2, 2]],
        [[1, 0], [0, 0], [2, 2]]
    ],
    "current_player": 1
}
```

- `palette`: id boje → HEX vrednost.
- `board`: matrica, svaki element je `[boja, vlasnik]`, gde je vlasnik `0` = neutralno,
  `1` = P1, `2` = P2.
- `current_player`: igrač na potezu.

## Faza III – Min-Max i heuristika (rok 04.01.2027.) (str. 26–27)

Plan izrade: [plan_faza_ii_iii.md](plan_faza_ii_iii.md), zadaci 6–9.

- [ ] Min-Max sa alfa-beta odsecanjem:
  - ulaz: trenutno stanje igre, igrač na potezu i maksimalna dubina pretraživanja;
  - izlaz: boja koju računar bira kao potez;
  - kad se dostigne zadata dubina, stanje se ocenjuje heuristikom.
- [ ] Heuristika (procena stanja) na osnovu trenutnog stanja table. Uzima u obzir sve bitne
      činjenice, npr. mogućnost potpunog osvajanja protivničkog regiona. Pobedničko stanje ima
      najveću ocenu, izgubljeno najmanju.
- [ ] Partija između čoveka i računara.

Materijali predmeta za ovu fazu: računske vežbe
[`VI - 5 - Algoritmi trazenja u Python-u (III deo).pdf`](../../docs/refs/vezbe/VI%20-%205%20-%20Algoritmi%20trazenja%20u%20Python-u%20(III%20deo).pdf)
(Min-Max, alfa-beta odsecanje, iks-oks) i predavanje
[`4 Trazenje - Heuristika Igre.pdf`](../../docs/refs/predavanja/4%20Trazenje%20-%20Heuristika%20Igre.pdf).
