# Kostur pretrage (AT1)

Četiri algoritma iz AT1 (`breadth_first_search`, `depth_first_search`, `hill_climbing_search`,
`best_first_search`) imaju isti kostur. Svako rešenje lab 3 i 4 koje polazi od njih piše taj
kostur **red po red**, a menja samo ono što zadatak traži `[L3]`. Razlike između četiri algoritma
su u [varijante.md](varijante.md), a izmene za lab 3 u [izmene.md](izmene.md).

Kod koji se pokreće, sa grafom i pozivom sa slajda:
[at1/primer01_breadth_first_search.py](../../../examples/vezbe/at1/primer01_breadth_first_search.py).

## Kod

`breadth_first_search` sa AT1 str. 9–11. Od slajda se razlikuje u dve stvari: `is end` je
zamenjeno sa `== end` ([zamene.md](../zamene.md#odluke)) i nema `process(node)` (`[F3]`).

```python
import queue


def breadth_first_search(graph, start, end):
    if start == end:
        path = list()
        path.append(start)
        return path
    queue_nodes = queue.Queue(len(graph))
    visited = set()
    prev_nodes = dict()
    prev_nodes[start] = None
    visited.add(start)
    queue_nodes.put(start)
    found_dest = False
    while (not found_dest) and (not queue_nodes.empty()):
        node = queue_nodes.get()
        for dest in graph[node]:
            if dest not in visited:
                prev_nodes[dest] = node
                if dest == end:
                    found_dest = True
                    break
                visited.add(dest)
                queue_nodes.put(dest)
    path = list()
    if found_dest:
        path.append(end)
        prev = prev_nodes[end]
        while prev is not None:
            path.append(prev)
            prev = prev_nodes[prev]
        path.reverse()
    return path
```

## Početak

- **Početni čvor je cilj:** tri reda kao gore. Ne piše se `return [start]`.
- **Strukture se prave praznim konstruktorom, pa se pune:**
  - `visited = set()`, pa `visited.add(start)`. Ne piše se `{start}`, `set([start])` ni `set(start)`.
  - `prev_nodes = dict()`, pa `prev_nodes[start] = None`. Ne piše se `{start: None}`.
  - `path = list()`. Ne piše se `path = []`.
- Redosled naredbi je kao na slajdu: red, `visited`, `prev_nodes`, upis starta u `prev_nodes`,
  upis u `visited`, `put` u red, zastavica.
- **Red:** `queue.Queue(len(graph))`. Veličina je `len(graph)` jer, uz `visited`, svaki čvor uđe u
  red najviše jednom. Kada to ne važi, piše se `queue.Queue()` (vidi [izmene.md](izmene.md)).

## Petlja

- Uslov petlje je tačno `while (not found_dest) and (not queue_nodes.empty()):`, sa zagradama.
- Čvor se uzima sa `node = queue_nodes.get()`.
- Sledbenici se obilaze sa `for dest in graph[node]:`.
- Unutar petlje redosled je uvek isti:
  1. `if dest not in visited:`
  2. `prev_nodes[dest] = node` (pre provere cilja, da bi put mogao da se napravi)
  3. `if dest == end:` → `found_dest = True` i `break`
  4. `visited.add(dest)`
  5. `queue_nodes.put(dest)`
- Kad je cilj nađen, **ne piše se `return` iz petlje**. Postavlja se zastavica, petlja se prekida
  sa `break`, a put se pravi posle petlje.
- Prazan red se proverava sa `queue_nodes.empty()`. Ne piše se `while queue_nodes:` (objekat reda
  je uvek „istinit”) ni `qsize()`.

## Kraj

- Put se pravi iz `prev_nodes`, od cilja ka startu, petljom `while prev is not None:`.
- Put se okreće sa `path.reverse()`, pa `return path`. **Ne piše se** `path[::-1]` ni
  `reversed(path)`.
- Kad cilj nije nađen, vraća se prazna lista `path` (zato `path = list()` stoji pre `if found_dest:`).
- `None` se proverava sa `is` i `is not`, a čvorovi sa `==`.

## Isto u sva četiri algoritma iz AT1

- Isti potpis: `(graph, start, end)`.
- Isti početak (osim strukture za obradu), isti kraj (građenje puta).
- Iste strukture: `visited` (skup), `prev_nodes` (rečnik), `path` (lista).
- Ista zastavica `found_dest` i isti uslov petlje (samo se menja ime strukture).
- Red iz modula `queue`, uvezenog sa `import queue`.
