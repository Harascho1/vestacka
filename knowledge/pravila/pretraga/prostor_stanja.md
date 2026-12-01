# Prostor stanja (lab 4)

Algoritam je isti kao na vežbama ([varijante.md](varijante.md), [a_star.md](a_star.md)). Menja se
samo odakle dolaze sledbenici i kako se proverava cilj.

## Samo algoritmi sa heuristikom

U lab 4 se koriste **samo** algoritmi sa heuristikom. Ovo pravilo važi za svaki zadatak lab 4.

| Dozvoljeno | Struktura | Izvor |
|---|---|---|
| `hill_climbing_search` (planinarenje) | `queue.LifoQueue()`, sledbenici uređeni po `h` | AT1 str. 41–43 |
| `best_first_search` (prvo-najbolji) | `queue.PriorityQueue()` sa parom `(h, stanje)` | AT1 str. 56–58 |
| `a_star` | `open_set`, `closed_set`, `g`, izbor po `g + h` | AT2 str. 30–33 |

- **Ne koriste se** `breadth_first_search` ni `depth_first_search`, ni kad bi dali tačno
  rešenje (npr. najmanji broj koraka iz širine).
- Svako rešenje ima funkciju `h_function(stanje, ...)` i algoritam je stvarno koristi: po njoj
  se uređuju sledbenici (planinarenje), red sa prioritetom (prvo-najbolji) ili izbor čvora (A*).
  Heuristika koja svim sledbenicima daje istu vrednost ne ispunjava pravilo.
- U zaglavlju fajla piše šta heuristika meri i zašto vodi ka cilju.
- Izbor algoritma:
  - zadatak traži **najkraći** put ili najmanji broj koraka → `a_star`, sa heuristikom koja ne
    precenjuje broj preostalih koraka (u zaglavlju piše zašto ne precenjuje);
  - zadatak ne traži najkraći put, nego bilo koji put do cilja → `best_first_search` (lab 4,
    zadaci 5 i 7) ili `hill_climbing_search`;
  - treba postaviti sve delove (domine, figure, cifre), pa su sva rešenja iste dužine →
    `hill_climbing_search`, sa heuristikom koja broji ono što se više ne može postaviti, pa se
    ćorsokaci obrađuju poslednji (lab 4, zadaci 4, 9, 10).

## Pravila iz teksta vežbe `[L4]` (LAB4 str. 1)

- **Graf stanja se ne pravi unapred.** Sledeća stanja daje operator promene stanja, funkcija
  `nova_stanja`. Ne piše se rečnik svih stanja, pa pretraga nad njim.
- **Cilj proverava posebna funkcija** `cilj`. Ne piše se poređenje sa ciljem u petlji pretrage.
- **Ne koriste se formalna pravila koja direktno daju rešenje** (npr. formula za redosled poteza).
  Rešenje mora da nađe pretraga.

## Šta se menja u kosturu

Za planinarenje i prvo-najbolji (A* je u [a_star.md](a_star.md)):

| Na vežbama (graf) | U prostoru stanja (lab 4) |
|---|---|
| `for dest in graph[node][1]:` | `for dest in nova_stanja(node, ...):` |
| `graph[dest][0]` (heuristika iz grafa) | `h_function(dest, ...)` |
| `if start == end:` | `if cilj(start, ...):` |
| `if dest == end:` | `if cilj(dest, ...):`, pa `end = dest` |
| `queue.LifoQueue(len(graph))`, `queue.PriorityQueue(len(graph))` | `queue.LifoQueue()`, `queue.PriorityQueue()` (broj stanja nije poznat) |
| argumenti `(graph, start, end)` | početno stanje i podaci problema (tabla, ciljno stanje, ...) |

- Kad cilj nije jedno poznato stanje, `end` se ne dobija argumentom. Pre petlje stoji
  `end = None`, a kad `cilj(dest, ...)` važi, piše se `end = dest`. Posle petlje put se pravi od
  `end`, kao u [kostur.md](kostur.md#kraj).
- Sva ostala imena sa vežbi ostaju: `start`, `node`, `dest`, `destinations`, `element`,
  `dest_heur`, `visited`, `prev_nodes`, `path`, `found_dest`, i kad su čvorovi stanja.

## Funkcije problema

| Funkcija | Vraća | Pravilo | Izvor |
|---|---|---|---|
| `nova_stanja(stanje, ...)` | listu ili generator stanja | ne menja `stanje`; svako novo stanje je nova vrednost | AT3 str. 7, 123; AT2 str. 34 |
| `cilj(stanje, ...)` | `True` ili `False` | posebna funkcija, poziva se iz pretrage | `[L4]`, odluka za ime |
| `h_function(stanje, ...)` | broj | za A*, prvo-najbolji, planinarenje | AT2 str. 35 |
| `validno(...)` | `True` ili `False` | provera ispravnosti stanja ili polja | AT3 str. 122, AT2 str. 34 |

- Funkcija problema dobija kroz argumente sve što joj treba (tablu, ciljno stanje, broj
  lokvanja). Ne čita promenljive modula `[F1]`.
- Ako je `nova_stanja` generator (`yield`), a potrebna je lista, piše se
  `list(nova_stanja(stanje))` (AT3 str. 126).
- Operator **vraća novo stanje i ne menja dato** (`igraj`, AT3 str. 123):

```python
def igraj(pos, igrac, stanje):
    if polje_ima(pos, None, stanje):
        return [[igrac if pos[0] == i and pos[1] == j else stanje[i][j]
                 for j in range(0, 3)] for i in range(0, 3)]
    return stanje
```

## Oblik stanja

- Stanje je **nepromenljivo**: `tuple`, `str` ili `frozenset`, i ugnježdeno (`tuple` tuple-ova).
  Ne koristi se `list`, `set` ni `dict`.
- Razlog: stanje se stavlja u `visited` i koristi kao ključ u `prev_nodes` i `g`, pa mora da ima
  heš. Na vežbama se stanje za A* pretvara u tuple (`tuple(start, )`, AT2 str. 30).
- Kad se stanje stavlja u `queue.PriorityQueue` kao `(f, stanje)`, stanje mora biti i
  **uporedivo** (tuple, string), jer se kod jednakog `f` porede stanja.
- U Min-Max za igru (AT3) stanje je lista lista, jer se ne stavlja u skup. U lab 4 važi pravilo
  iznad.
