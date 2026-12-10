# CSP (lab 5)

Tekst lab 5 traži backtracking sa forward checking tehnikom i jednom heuristikom (MRV, Degree ili
LCV), uz napomenu „za izradu zadataka izmeniti algoritam traženja po dubini” `[L5]`. Slajdovi
računskih vežbi (CSP) rade bojenje grafa i 4 kraljice ručno, korak po korak `[C1]` `[C2]`, a
predavanje (PZO) daje definicije heuristika `[C3]`. Ni jedan materijal nema Python kod za CSP, pa
je kod ispod **odluka** repozitorijuma, napisana po rešenjima u `examples/lab5/`. Gde slajdovi
imaju primer, rešenje mora da da isti rezultat i isti prikaz kao slajd.

## Algoritam

- Polazi se od `depth_first_search` ([varijante.md](varijante.md#dubina-at1-str-2426)) u obliku
  za prostor stanja iz lab 4 ([prostor_stanja.md](prostor_stanja.md#šta-se-menja-u-kosturu)):
  `nova_stanja`, `cilj`, `end = None`, `queue.LifoQueue()` bez veličine i
  `for dest in reversed(nova_stanja(node, ...)):`.
- Backtracking je sam stek: na njemu su stanja sa neisprobanim vrednostima, pa kad stanje nema
  sledbenika, sledeći `get()` vraća pretragu na poslednji izbor. Ne piše se rekurzivni
  backtracking `[F5]`.
- `visited`, `prev_nodes` i građenje puta ostaju kao u kosturu. Prostor je stablo, pa `visited`
  nikad ne odbaci stanje, ali kostur se ne menja bez potrebe.
- Funkcija vraća put: niz stanja od početnog do potpune dodele. Rešenje je `dict(put[-1][0])`.
- Pravilo „samo algoritmi sa heuristikom” važi za lab 4, a ne za lab 5. Ovde tekst vežbe traži
  dubinu, a heuristike su MRV, Degree i LCV, ne `h_function`.
- Cilj se proverava pri pravljenju sledbenika, a sledbenici se obilaze obrnutim redom. Zato
  poslednja promenljiva dobija poslednju vrednost iz svog domena. Tada su sve njene vrednosti
  rešenja, pa to ne menja heuristiku.

## Stanje

- `stanje = (dodela, domeni)`, oba tuple ([prostor_stanja.md](prostor_stanja.md#oblik-stanja)):
  - `dodela`: parovi `(promenljiva, vrednost)` redom kojim su dodeljeni; zadata polja su prva;
  - `domeni`: parovi `(promenljiva, tuple(vrednosti))` za promenljive bez vrednosti, uvek istim
    redom.
- `cilj(stanje)` je `len(stanje[1]) == 0`. Forward checking je ostavio samo vrednosti koje
  poštuju ograničenja, pa je potpuna dodela rešenje.

## Funkcije

| Funkcija | Šta radi |
|---|---|
| `suzi_domene(domeni, promenljiva, vrednost, ...)` | forward checking: novi domeni ostalih promenljivih bez dodeljene, bez vrednosti koje se kose sa novom dodelom |
| `izbor_promenljive(domeni, ...)` | MRV: `min(domeni, key=lambda x: len(x[1]))[0]`; Degree: `max(domeni, key=lambda x: stepen(x[0], ...))[0]` |
| `stepen(promenljiva, domeni, ...)` | Degree: broj promenljivih bez vrednosti sa kojima promenljiva ima ograničenje |
| `broj_vrednosti(domeni)` | LCV: zbir veličina domena posle forward checking-a |
| `nova_stanja(stanje, ...)` | bira promenljivu i za svaku vrednost iz domena pravi stanje, osim kad neki domen ostane prazan |
| `cilj(stanje)` | sve promenljive imaju vrednost |

- Stanje u kom je neki domen prazan se ne pravi:
  `if all(len(domen) > 0 for _, domen in novi_domeni):`.
- LCV bira redosled vrednosti, a ne promenljivu, pa se uzima prva promenljiva bez vrednosti
  (`domeni[0][0]`). Sledbenici se vraćaju kao
  `sorted(rezultat, key=lambda x: broj_vrednosti(x[1]), reverse=True)`: prva je vrednost koja
  ostalima ostavlja najviše vrednosti, tj. koja ih najmanje ograničava.
- Izjednačenje: `min` i `max` vraćaju prvi element, a `sorted` je stabilan i sa `reverse=True`.
  Zato kod izjednačenja ostaje redosled promenljivih i domena.
- Kad je graf ograničenja potpun (kraljice), Degree svima daje isti stepen. To se ne zaobilazi,
  nego se navodi u zaglavlju kao `Napomena:`.
- Degree je dinamički, kao u predavanju: broje se ograničenja sa promenljivama **bez vrednosti**
  `[C3]`, a ne svi susedi u grafu.
- Izjednačenja se ne podešavaju tako da kod pogodi slajd. Gde slajd kod izjednačenja bira drugu
  vrednost ili promenljivu (Degree bira 4 pre 1, LCV za kraljice bira K1 = 3 posle K1 = 1), kod
  zadržava redosled, a `Napomena:` u zaglavlju kaže šta se razlikuje i zašto.

## Imena i fajlovi

- Glavna funkcija je `problem_heuristika`, sa imenom heuristike kao u tekstu zadatka:
  `bojenje_grafa_mrv`, `kraljice_degree`, `sudoku_lcv`, `magicni_kvadrat_mrv`. Fajl je
  `zadatakNN_<ime funkcije>.py`.
- Promenljiva i vrednost po problemu: `cvor` i `boja` (bojenje), `vrsta` i `kolona` (kraljice),
  `pos` i `broj` (sudoku, magični kvadrat). Druga promenljiva u forward checking-u je `drugi`,
  `druga` ili `drugi_pos`.
- U bojenju grafa promenljiva je čvor grafa, pa se zove `cvor`. Čvor pretrage je stanje i on se i
  dalje zove `node` i `dest` ([imena.md](../imena.md)).
- Problem sa tablom dobija veličinu argumentom sa podrazumevanom vrednošću (`n=4`) `[F1]`, a
  boje kao `boje=("R", "G", "B")`, kao na slajdovima `[C1]`.
- Kraljice su kao na slajdovima `[C2]`: promenljiva je vrsta i (kraljica Ki), vrednost je kolona,
  a vrste i kolone se broje od 1 (`range(1, n + 1)`). Sudoku i magični kvadrat indeksiraju
  matricu, pa je `pos` od 0.

## Zaglavlje i main blok

- Zaglavlje je kao u lab 4 ([opste.md](../opste.md#fajl-rešenja)), a uz to opisuje CSP
  (promenljive, domeni, ograničenja), heuristiku i šta radi forward checking.
- Bojenje grafa i kraljice koriste primer sa slajdova: graf `1: [2, 3], 2: [1, 3, 5],
  5: [2, 3, 4], 4: [3, 5], 3: [1, 2, 4, 5]` (čvorovi redom 1, 2, 5, 4, 3, kao „Order” na slajdu)
  i 4 kraljice. `Napomena:` u zaglavlju navodi strane slajdova i rezultat sa slajda.
- Sudoku i magični kvadrat nemaju primer u materijalu, pa main blok ima svoj.
- Domen se ispisuje kao na slajdovima: sve vrednosti redom, a obrisana je „-” (`{-,G,B}`,
  `{-,-,3,4}`). To radi `domen_u_tekst`. Bojenje i kraljice ispisuju tabelu `tabela_u_tekst`:
  kolona po promenljivoj, red po stanju puta, dodeljena vrednost ili domen. Sudoku i magični
  kvadrat ispisuju red po koraku: polje, domen, upisan broj.
- Ispod ispisa je komentar `# očekivano (...)` sa izlazom i stranom slajda sa kojom se poredi.
- Put sadrži samo uspešnu granu, pa ispis nema „X” (isprobana vrednost) ni „FC: failure” sa
  slajdova.

## Primeri sa vežbi (`examples/vezbe/csp/`)

Slajdovi CSP rešavaju primere ručno `[C1]` `[C2]`, bez koda. U `examples/vezbe/csp/` je za svaki
niz slajdova jedan fajl, sa kodom koji ispisuje iste korake. Kod je kao u lab 5, uz ove razlike:

- Funkcija vraća `koraci`: svako stanje redom kojim ga pretraga skine sa steka, a na kraju ciljno
  stanje. Ne vraća put, jer slajd prikazuje i neuspele korake. Zato nema `prev_nodes` ni građenja
  puta.
- Stanje sa praznim domenom se pravi. `nova_stanja` za njega vraća praznu listu
  (`ima_prazan_domen`), pa se neuspeli korak vidi u tabeli kao red sa „FC: failure”, kao na
  slajdu. U rešenjima lab 5 se takvo stanje ne pravi.
- Backtracking bez forward checking-a (primer 1): domeni se ne sužavaju, a `u_skladu` proverava
  da boja nije ista kao boja nekog obojenog suseda.
- MRV i Degree zajedno (primer 5): `izbor_promenljive` prvo nađe promenljive sa najmanjim domenom,
  pa među njima uzme onu sa najvećim stepenom.
- Pomoćne funkcije (`suzi_domene`, `ima_prazan_domen`, `stepen`, `broj_vrednosti`, ispis) su
  obične `for` petlje, da se lakše prate i pamte.
- Tabela ne prikazuje „X” (isprobanu vrednost) sa slajdova kraljica. Neuspeli pokušaj se vidi kao
  poseban red.
- I ovde važi da se redosled vrednosti i izjednačenja ne podešavaju prema slajdu. Gde slajd bira
  drugačije, `Napomena:` u zaglavlju kaže šta se razlikuje.
