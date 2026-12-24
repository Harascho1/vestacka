# Opšta pravila

Važe za svaki fajl u `labs/` i `examples/`. Pravila o čistim funkcijama su u
[funkcionalni_stil.md](funkcionalni_stil.md).

## Fajl rešenja

- Jedan zadatak je u jednom fajlu: `labs/labN/zadatakNN_imefunkcije.py`, gde je `NN`
  dvocifren broj zadatka (`zadatak03_udaljenosti.py`). (pravilo repozitorijuma, `CLAUDE.md`)
- Redosled u fajlu je uvek isti:
  1. zaglavlje (docstring modula),
  2. importi,
  3. funkcije, pomoćne pre glavne,
  4. blok `if __name__ == "__main__":`.
- **Zaglavlje** počinje redom `"""Lab vežba N – Zadatak M: naslov`, a posle praznog reda sledi
  kratak opis zadatka. U lab 3, 4 i 5 tu piše i koji algoritam sa vežbi je izmenjen i kako. U lab
  4 i 5 piše i šta je stanje, šta radi operator (`nova_stanja`), a šta `cilj`. U lab 5 piše i
  CSP (promenljive, domeni, ograničenja), heuristika i forward checking
  ([csp.md](pretraga/csp.md)). U lab 6 piše kodiranje, dobrota, operatori i parametri
  ([genetski.md](genetski.md#zaglavlje-i-main-blok)). U lab 7 piše predobrada, modeli i obučavanje
  ([neuronske_mreze.md](neuronske_mreze.md)).
- Kad primer iz PDF-a greši ili zove funkciju drugim imenom, to se navodi u zaglavlju kao
  `Napomena:` (lab 1, zadaci 7 i 12).
- **Blok `main`** poziva primer iz PDF-a.

## Primeri sa vežbi (`examples/`)

Kod sa slajdova računskih vežbi, prenet tako da se pokreće. Spisak:
[pregled_resenja.md](../pregled_resenja.md).

- Putanja je `examples/<oznaka>/primerNN_ime.py`. Oznaka je izvor iz
  [reference.md](../reference.md), malim slovima: `py1`, `py2`, `at1`, `at2`, `at3`, `csp`, `ga`,
  `evo`. `NN` je redni broj primera u tom PDF-u, a `ime` je ime glavne funkcije ili teme
  (`primer01_breadth_first_search.py`, `primer02_konj.py`).
- Zaglavlje počinje redom `"""Računske vežbe AT1 – Primer 1: naslov`. Posle praznog reda sledi šta
  primer radi, strane u PDF-u i fajl sa pravilima u `knowledge/` za taj kod.
- Kod je **red po red kao na slajdu**, sa imenima sa slajda (i `camelCase`, npr. `factorialRR`).
  Menja se samo ono što pravila izričito ispravljaju: `is` → `==`, `set(start)` →
  `set()` pa `add` ([zamene.md](zamene.md#odluke)), klasa `Symbol` → stringovi, bez anotacija i bez
  `process(node)`. Svaka izmena se navodi u zaglavlju kao `Napomena:`.
- Kad primer namerno pokazuje ono što se u rešenjima ne piše (`print` u funkciji, podrazumevani
  argument `memo={}` koji se menja, lambda izraz dodeljen imenu na nivou modula), ostaje kao na
  slajdu, a `Napomena:` kaže zašto se tako ne piše u rešenjima.
- Slajdovi CSP nemaju kod, nego primere rešene ručno, korak po korak. Zato su primeri u
  `examples/csp/` naš kod, napisan po [csp.md](pretraga/csp.md#primeri-sa-vežbi-examplescsp),
  koji ispisuje iste korake kao slajd. Zaglavlje kaže da slajd nema kod, a `Napomena:` navodi
  gde se tok razlikuje od slajda i zašto.
- Slajdovi GA imaju kod samo za ranac (str. 12–20), a ostale primere rešavaju ručno. Predavanje
  EVO nema kod. Primeri u `examples/ga/` i `examples/evo/` su zato kod sa slajda
  (`primer01_ranac.py`) i naš kod koji ponavlja ručne primere, sa parovima, tačkama prelaska i
  mutiranim genima sa slajda kao ulazom ([genetski.md](genetski.md#primeri-sa-vežbi-examplesga-i-examplesevo)).
  Zaglavlje primera iz predavanja počinje redom `"""Predavanje EVO – Primer 1: naslov`.
- Kad slajd nema poziv ili rezultat, poziv se piše po tekstu primera, a rezultat se dobija
  pokretanjem. Kad rezultat zavisi od pokretanja (izjednačenje u skupu stringova), komentar
  navodi sve moguće rezultate i zašto.

```python
"""Lab vežba 3 – Zadatak 3: udaljenosti od čvora

Za usmereni graf i početni čvor S vraća niz parova (čvor, udaljenost od S).

Izmena breadth_first_search sa vežbi: nema ciljnog čvora, pa se obilazi ceo
deo grafa dostupan iz S. ...
"""

import queue


def udaljenosti(graph, start):
    ...


if __name__ == "__main__":
    graf = {...}
    print(udaljenosti(graf, "A"))
```

## Importi `[I1]`

- Importi su na vrhu fajla, odmah posle zaglavlja. Ne pišu se unutar funkcije.
- Dozvoljena su samo četiri oblika (PY2 str. 39):
  `import m`, `from m import f`, `from m import *`, `from m import f as g`.
- **Relativni import (`from . import f`) se ne koristi**: „nećemo ih koristiti” (PY2 str. 39).

Kako se uvozi svaki modul iz materijala:

| Modul | Import | Upotreba | Izvor |
|---|---|---|---|
| `queue` | `import queue` | `queue.Queue(...)`, `queue.LifoQueue(...)`, `queue.PriorityQueue(...)` | AT1 str. 9, 24, 56 |
| `functools` | `from functools import reduce` (isto `cache`, `lru_cache`, `partial`) | `reduce(f, kolekcija)` | PY2 str. 45, 47–49 |
| `itertools` | `from itertools import pairwise` ili `from itertools import *` | `pairwise(lista)` | PY2 str. 51, 61 |
| `operator` | `import operator` | `operator.add`, `operator.pow` | PY2 str. 50 |
| `re` | `import re` | `re.findall(r"...", s)` | PY2 str. 62–64 |
| `tail_recursive` | `from tail_recursive import tail_recursive` | `@tail_recursive`, `f.tail_call(...)` | PY2 str. 40–41 |
| `random` | `import random` | `random.seed(seed)`, `random.random()`, `random.randint(a, b)`, `random.choice(lista)`, `random.uniform(a, b)`; `random.sample(geni, k)` za permutacije (odluka) | GA str. 14–20 |
| `math` | `import math` | `math.cos(x)`, `math.pi`, samo u lab 6, zadatak 6 (odluka) | [genetski.md](genetski.md#biblioteke) |
| `copy`, `pandas`, `torch` | `import pandas as pd`, `import torch.nn as nn`, `from torch.utils.data import Dataset, DataLoader` | samo u lab 7 | NM str. 41 |

- `queue` se uvozi celim modulom i klase se pišu sa prefiksom (`queue.Queue`), kao u AT1.
  Ne piše se `from queue import Queue`.

## Funkcije

- **U rešenjima (`labs/`) i primerima (`examples/`) nema docstring-a u funkciji.**
  Opis je u zaglavlju fajla. (odluka: nijedna funkcija na vežbama nema docstring)
- **U kodu projekta (`projekat/`) docstring u funkciji je dozvoljen** i piše se odmah ispod reda
  `def`.
- Kratak `#` komentar u redu iznad koda je dozvoljen (AT3 str. 122, PY2 str. 61).
- **Nema anotacija tipova** (`def f(x: int) -> list`). Kod algoritama sa vežbi ih skoro nema,
  samo `pos: tuple` i `stanje: list[list]` (AT3 str. 122 i 130). U PY2 su anotacije tema
  predavanja (str. 10), a ne način pisanja.
- Lab 1: pomoćne funkcije se ne pišu `[L1]`, vidi [lab1.md](lab1.md). Lab 3, 4 i 5: pomoćne
  funkcije su dozvoljene `[L3]` (za lab 5 odluka, [csp.md](pretraga/csp.md)). Lab 6: izbor
  roditelja, rekombinacija, mutacija i zamena populacije su posebne funkcije `[L6]`
  ([genetski.md](genetski.md)).

## Klase i dunder imena

- **Ne pišu se klase**, osim u lab 7, gde ih traži tekst vežbe
  ([neuronske_mreze.md](neuronske_mreze.md#odstupanja-od-ostalih-pravila)). Jedina klasa na vežbama je `Symbol` (AT3 str. 5). Ona služi samo da se
  čvorovi pišu bez navodnika, a rešenja za čvorove koriste stringove i tuple.
- U projektu je prihvaćena klasa `IgraGUI` za GUI
  ([odstupanja u projektu](README.md#odstupanja-u-projektu)).
- Od imena oblika `__ime__` koriste se samo ona sa liste u [dunder.md](../dunder.md). Specijalne
  metode (`__init__`, `__eq__`, `__lt__`, ...) se ne definišu, osim `__init__`, `__len__` i
  `__getitem__` u lab 7.

## Ispis i unos `[F3]`

- `print` i `input` stoje **samo** u bloku `if __name__ == "__main__":`, ili u posebnoj funkciji
  koja služi samo za prikaz ili igru, kao `print_table` i `igra` (AT3 str. 130–131). U lab 7
  ispisuje i `train`, posle svake epohe `[L7]`.
- Funkcija koja računa rešenje nema `print`. Ono što bi ispisala, vraća sa `return`.
- Poziv `process(node)` iz kostura sa vežbi se izostavlja, jer je to mesto za ispis (AT1 str. 10).

## Izrazi

- Uslovni izraz `a if uslov else b` je dozvoljen (AT3 str. 7 i 11, PY2 str. 21):
  `return stablo[stanje] if stanje in stablo else None`.
- `is` i `is not` se koriste **samo** sa `None` (`prev is not None`, `node is None`). Sve ostalo
  se poredi sa `==`. Razlog je u [zamene.md](zamene.md).
- `match`/`case` je dozvoljen (PY2 str. 66–68), pa zato važi Python ≥ 3.10 `[V1]`.
