# CSP (lab 5)

Tekst lab 5 traži backtracking sa forward checking tehnikom i jednom heuristikom (MRV, Degree ili
LCV), uz napomenu „za izradu zadataka izmeniti algoritam traženja po dubini” `[L5]`. Materijal
predmeta (AT1–AT3, PY2, predavanja u `docs/refs/`) nema kod za CSP, pa je sve ispod **odluka**
repozitorijuma, napisana po rešenjima u `examples/lab5/`.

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
  boje kao `boje=("crvena", "zelena", "plava")`.

## Zaglavlje i main blok

- Zaglavlje je kao u lab 4 ([opste.md](../opste.md#fajl-rešenja)), a uz to opisuje CSP
  (promenljive, domeni, ograničenja), heuristiku i šta radi forward checking.
- PDF nema primere, pa main blok ima svoj primer, a `Napomena:` u zaglavlju kaže odakle je kad
  nije očigledno (mapa Australije, graf na kom se vidi LCV).
- Main blok ispisuje svaki korak (promenljiva, vrednost, šta je ostalo u domenima) i rešenje.
