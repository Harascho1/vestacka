# Izmene kostura (lab 3)

Zadatak se rešava izmenom algoritma sa vežbi: dodaju se argumenti, menja se povratna vrednost,
menja se deo koda i dodaju se funkcije `[L3]`. Sve ostalo ostaje kao u
[kostur.md](kostur.md). Ovde su izmene koje se ponavljaju i kako se pišu.

## Jedan obilazak

- Zadatak se rešava **jednim** obilaskom grafa, osim kad tekst kaže drugačije `[L3]` (lab 3,
  zadaci 2 i 5 dozvoljavaju više poziva).
- Ne pravi se novi algoritam „od nule”. Polazi se od funkcije sa vežbi i ona se menja.

## Obilazak celog grafa (nema cilja)

Kad zadatak ne traži put do cilja (udaljenosti, broj komponenti, visina stabla):

- argument `end` se izostavlja;
- nema zastavice `found_dest` ni `break`;
- uslov petlje je `while not queue_nodes.empty():`.

```python
def udaljenosti(graph, start):
    queue_nodes = queue.Queue(len(graph))
    udaljenost = dict()
    udaljenost[start] = 0
    queue_nodes.put(start)
    while not queue_nodes.empty():
        node = queue_nodes.get()
        for dest in graph[node]:
            if dest not in udaljenost:
                udaljenost[dest] = udaljenost[node] + 1
                queue_nodes.put(dest)
    return list(udaljenost.items())
```

## Nova struktura po čvoru

- Rečnik ili skup koji se puni po čvoru (kao `visited` i `prev_nodes`) pravi se isto kao oni:
  prazan konstruktor, pa upis za start. `udaljenost = dict()`, pa `udaljenost[start] = 0`.
  Ne piše se `udaljenost = {start: 0}`.
- Kad nova struktura ima iste ključeve kao `visited`, ona zamenjuje `visited`
  (`if dest not in udaljenost:`). Ne čuvaju se dve strukture sa istim sadržajem.
- Ime nove strukture je srpsko ([imena.md](../imena.md)).

## Putevi u redu (stablo traženja)

U stablu traženja se čvor ne ponavlja **unutar puta**, ali sme u različitim granama `[S1]`. Tada
se u red stavljaju putevi, a ne čvorovi, i nema `visited`.

```python
    queue_paths = queue.Queue()
    queue_paths.put([start])
    while not queue_paths.empty():
        path = queue_paths.get()
        for dest in graph[path[-1]]:
            if dest not in path:
                queue_paths.put(path + [dest])
```

- Red se zove `queue_paths` (stek `stack_paths`).
- Provera ponavljanja je `if dest not in path`.
- Novi put je `path + [dest]`. **Ne piše se** `path.append(dest)`, jer bi svi sledbenici delili
  istu listu (`[F2]`).

## Veličina reda

| Slučaj | Red |
|---|---|
| graf postoji i svaki čvor u red ulazi najviše jednom (ima `visited`) | `queue.Queue(len(graph))` |
| u redu su putevi | `queue.Queue()` |
| isti čvor može više puta u red (npr. `PriorityQueue` sa cenama) | `queue.PriorityQueue()` |
| graf ne postoji, stanja pravi operator (lab 4) | `queue.LifoQueue()` ili `queue.PriorityQueue()`, bez veličine |

Razlog (odluka): argument je najveći broj elemenata u redu. `put` na pun red čeka da ga neko
isprazni, a pošto druge niti nema, program se zaglavi zauvek. Puteva i ponovljenih čvorova može
biti više od `len(graph)`.

## Zabranjeni čvorovi i grane

- Kad pretraga dobija čvorove ili grane koje ne sme da koristi, oni se prosleđuju kao novi
  argumenti tipa `frozenset` (lab 3, zadaci 2, 16, 19).
- Novi skup se pravi sa `|`: `zabranjeni_cvorovi = zabranjeni_cvorovi | frozenset(path[1:-1])`
  (lab 3, zadatak 2). Argument se ne menja (`[F2]`).
- Uslov se dopisuje u postojeći `if`, u zagradama, svaki deo u svom redu:

```python
            if (dest not in visited
                    and dest not in zabranjeni_cvorovi
                    and (node, dest) not in zabranjene_grane):
```

## Povratna vrednost

- Funkcija vraća ono što zadatak traži (broj, listu parova, rečnik, graf). Kad je rezultat
  graf, on je u istom formatu kao grafovi na vežbama `[A1]` `[A2]`.
- Kad zadatak traži „niz” parova, vraća se lista tuple-ova: `list(udaljenost.items())`.
