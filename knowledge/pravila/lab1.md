# Lab 1 – funkcionalno programiranje

Važe i sva pravila iz [funkcionalni_stil.md](funkcionalni_stil.md). Ovde su ona koja su
posebna za lab 1. Alati su u `CLAUDE.md` (`[T1]`–`[T9]`), a `itertools` u
[itertools.md](../itertools.md).

## Jedna funkcija `[L1]`

- Svaki zadatak se rešava **u okviru jedne funkcije** (LAB1 str. 1). Rešenje ne poziva pomoćnu
  funkciju koju smo sami napisali.
- Funkcija se zove **tačno** kao u tekstu zadatka. Kad primer iz PDF-a koristi drugo ime, važi
  tekst, a razlika se navodi u zaglavlju (zadatak 7: `saberi`, a primer zove `operacija`).
- Druga verzija istog rešenja sme da bude u istom fajlu, kao posebna funkcija koja **takođe**
  sve radi sama (zadatak 7: `saberi` i `saberiReduce`).
- Rekurzivni poziv iste funkcije nije pomoćna funkcija i dozvoljen je (zadatak 10, `izbroj`).

## Telo funkcije

- Rešenje je **izraz** napravljen od funkcija višeg reda i comprehension-a.
- **Ne piše se petlja koja puni kolekciju** (`for` + `append`, `for` + `+=`). Comprehension je
  zamena za takvu petlju (PY2 str. 57).
- Pomoćna promenljiva pre `return` je dozvoljena (PY2 str. 10–11: `broj = ...`, pa `return`).

```python
# Ne
def zbir(lista):
    rezultat = []
    for i in range(len(lista) - 1):
        rezultat.append(lista[i] + lista[i + 1])
    return rezultat

# Da
def zbir(lista):
    return [x + y for x, y in pairwise(lista)]
```

## Koji alat za šta

| Potreba | Piše se | Izvor |
|---|---|---|
| ista operacija nad svakim elementom | `list(map(lambda x: ..., lista))` ili `[... for x in lista]` | PY2 str. 43, 59 |
| izbor elemenata po uslovu | `list(filter(lambda x: ..., lista))` ili `[x for x in lista if ...]` | PY2 str. 44, 59 |
| izbor između dve vrednosti za svaki element | `[a if uslov else b for x in lista]` | PY2 str. 58 |
| kolekcija u jednu vrednost | `reduce(lambda x, y: ..., lista)` ili `sum(...)` | PY2 str. 45, AT3 str. 125 |
| `reduce` kad rezultat nije istog tipa kao element | treći argument, početna vrednost: `reduce(f, lista, [])` | PY2 str. 46 |
| operator kao funkcija | `operator.add`, `operator.pow` | PY2 str. 50 |
| susedni parovi | `pairwise(lista)` ili `zip(lista, lista[1:])` | PY2 str. 28, 54 |
| međuzbirovi | `accumulate(lista)` | PY2 str. 53 |
| najmanji ili najveći po kriterijumu | `min(lista, key=...)`, `max(lista, key=...)` | PY2 str. 23–25 |
| prazna kolekcija u `min`/`max` | `default=...` | PY2 str. 24 |
| sortiranje | `sorted(lista, key=..., reverse=...)` | PY2 str. 26–27 `[F4]` |
| rečnik ili skup | `{k: v for ...}`, `{x for ...}` | PY2 str. 58 |
| ravnanje liste lista | `[item for sublist in lista for item in sublist]` | PY2 str. 60 |
| naziv tipa | `type(x).__name__` | LAB1, zadatak 2 |
| promenljiv broj argumenata | `def f(*elementi)` | PY1 str. 38, PY2 str. 32 |

## Pravila za alate

- `map` i `filter` vraćaju poseban objekat. Kad zadatak traži listu, oko poziva se **mora**
  staviti `list(...)` (PY2 str. 43–44: „neophodno prevesti u listu”). Isto važi za funkcije iz
  `itertools`.
- U comprehension-u uslov koji **izbacuje** element ide na kraj (`... for x in lista if uslov`),
  a uslov koji **bira vrednost** ide na početak i ima `else` (`a if uslov else b for x in lista`)
  (PY2 str. 58–59).
- `reduce` se uvozi iz `functools`, jer nije ugrađen: `from functools import reduce`
  (PY2 str. 45).
- `*args` se koristi kad primer iz PDF-a prosleđuje elemente kao zasebne argumente, a ne kao
  jednu listu (zadatak 5: `brojel([1, 2], [3, 4, 5], 'el', ['1', 1])`).
