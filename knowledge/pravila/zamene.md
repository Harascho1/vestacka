# Šta se piše umesto čega

Sve zamene na jednom mestu. Leva kolona se **ne piše**, a desna je ono što se piše. Objašnjenje
i primeri su u fajlu iz poslednje kolone. Zamene imena promenljivih su u [imena.md](imena.md).

## Kolekcije i funkcije

| Ne piše se | Piše se | Izvor | Detalji |
|---|---|---|---|
| `lista.sort()` | `sorted(lista)` | PY2 str. 26–27 `[F4]` | [funkcionalni_stil](funkcionalni_stil.md) |
| `lista.sort(key=f, reverse=True)` | `sorted(lista, key=f, reverse=True)` | PY2 str. 27 | |
| `for` petlja koja puni novu listu sa `append` (lab 1) | comprehension, `list(map(...))`, `list(filter(...))` | PY2 str. 57–59 `[T8]` | [lab1](lab1.md) |
| `map(...)` ili `filter(...)` vraćen kao rezultat | `list(map(...))`, `list(filter(...))` | PY2 str. 43–44 | [lab1](lab1.md) |
| petlja koja sabira ili množi u promenljivu (lab 1) | `reduce(...)` ili `sum(...)` | PY2 str. 45–46, AT3 str. 125 | [lab1](lab1.md) |
| `min(lista)` nad listom koja može biti prazna | `min(lista, default=...)` | PY2 str. 23–25 | |
| `max` ili `min` napisan petljom, kad se bira ceo element | `max(lista, key=lambda x: x[1])` | PY2 str. 24, AT3 str. 9 | |
| `path.append(dest)` nad putem iz reda | `path + [dest]` | `[F2]` | [funkcionalni_stil](funkcionalni_stil.md) |
| `skup.add(x)` nad argumentom | `skup \| {x}`, argument je `frozenset` | `[F2]` | [funkcionalni_stil](funkcionalni_stil.md) |
| menjanje stanja na mestu (`stanje[i][j] = x`) | novo stanje iz comprehension-a | AT3 str. 123 | [prostor_stanja](pretraga/prostor_stanja.md) |
| `print` u funkciji koja računa | `return` rezultata, `print` u `main` bloku | PY2 str. 9 `[F3]` | [opste](opste.md) |
| `global x` | argument `x` | PY2 str. 2 `[F1]` | [funkcionalni_stil](funkcionalni_stil.md) |
| `from . import f` | `from modul import f` | PY2 str. 39 `[I1]` | [opste](opste.md) |
| `from queue import Queue` | `import queue`, pa `queue.Queue(...)` | AT1 str. 9 | [opste](opste.md) |
| `x == None`, `x != None` | `x is None`, `x is not None` | AT1 str. 11, AT2 str. 9 | |
| `a is b` za stringove, tuple, brojeve | `a == b` | AT2 str. 9 (odluka, vidi dole) | |

## Algoritmi traženja

| Ne piše se | Piše se | Izvor | Detalji |
|---|---|---|---|
| `collections.deque` | `queue.Queue` | AT1 str. 9 | [kostur](pretraga/kostur.md) |
| lista kao stek (`append` i `pop`) | `queue.LifoQueue` | AT1 str. 24 | [varijante](pretraga/varijante.md) |
| `heapq` | `queue.PriorityQueue` | AT1 str. 56 | [varijante](pretraga/varijante.md) |
| rekurzivni DFS | `queue.LifoQueue` u petlji | AT1 str. 24–25 `[F5]` | [varijante](pretraga/varijante.md) |
| `while queue_nodes:`, `qsize()` | `not queue_nodes.empty()` | AT1 str. 10 | [kostur](pretraga/kostur.md) |
| `visited = {start}`, `set([start])`, `set(start)` | `visited = set()`, pa `visited.add(start)` | AT1 str. 9 | [kostur](pretraga/kostur.md) |
| `prev_nodes = {start: None}` | `prev_nodes = dict()`, pa `prev_nodes[start] = None` | AT1 str. 9 | [kostur](pretraga/kostur.md) |
| `return [start]` | `path = list()`, `path.append(start)`, `return path` | AT1 str. 9 | [kostur](pretraga/kostur.md) |
| `return` iz petlje kad je cilj nađen | `found_dest = True` i `break`, a put se gradi posle petlje | AT1 str. 10–11 | [kostur](pretraga/kostur.md) |
| `return path[::-1]`, `reversed(path)` | `path.reverse()`, pa `return path` | AT1 str. 11 | [kostur](pretraga/kostur.md) |
| `dest is end` | `dest == end` | AT2 str. 9 (odluka) | [kostur](pretraga/kostur.md) |
| `for dest in graph[node]` u dubini | `for dest in reversed(graph[node])` | AT1 str. 25 | [varijante](pretraga/varijante.md) |
| `sorted(sledbenici, key=..., reverse=True)` u planinarenju | lista `destinations` parova `(h, čvor)`, pa `sorted(destinations, reverse=True)` | AT1 str. 42 | [varijante](pretraga/varijante.md) |
| `open_set = set(start)` | `open_set = set()`, pa `open_set.add(start)` | AT2 str. 30 (odluka) | [a_star](pretraga/a_star.md) |
| `min(open_set, key=...)` u A* | petlja `for next_node in open_set` sa `node is None or ...` | AT2 str. 9 | [a_star](pretraga/a_star.md) |
| `while open_set:` u A* | `while len(open_set) > 0 and (not found_end):` | AT2 str. 9 | [a_star](pretraga/a_star.md) |
| `queue.Queue(len(graph))` kad čvor ili put može više puta u red | `queue.Queue()` | odluka | [izmene](pretraga/izmene.md) |
| `breadth_first_search`, `depth_first_search` u lab 4 | `hill_climbing_search`, `best_first_search` ili `a_star`, sa `h_function` | pravilo za lab 4 | [prostor_stanja](pretraga/prostor_stanja.md#samo-algoritmi-sa-heuristikom) |
| graf stanja napravljen unapred (lab 4) | operator `nova_stanja(stanje, ...)` | LAB4 str. 1 `[L4]` | [prostor_stanja](pretraga/prostor_stanja.md) |
| `dest == ciljno_stanje` kad je cilj uslov (lab 4) | posebna funkcija `cilj(dest, ...)` | LAB4 str. 1 `[L4]` | [prostor_stanja](pretraga/prostor_stanja.md) |
| stanje kao `list`, `set` ili `dict` | `tuple`, `str` ili `frozenset` | AT2 str. 30 | [prostor_stanja](pretraga/prostor_stanja.md) |

## Odluke

Na ova dva mesta kod sa vežbi ima grešku, pa se piše drugačije nego na slajdu.

- **`==` umesto `is` za čvorove.** AT1 piše `dest is end`, a AT2 `node == end` (str. 9). `is`
  pita da li je to isti objekat, a ne da li su vrednosti jednake. Na vežbama radi jer su čvorovi
  objekti klase `Symbol` (AT3 str. 5). Za stringove radi slučajno, a za tuple stanja iz lab 4
  ne radi: dva jednaka stanja su dva objekta, pa se cilj nikad ne nađe.
- **`set()` pa `add` umesto `set(start)`.** AT2 str. 8 piše `open_set = set(start)`. To pravi
  skup *elemenata* od `start`: `set("AB")` je `{'A', 'B'}`, a `set((3, 2))` je `{2, 3}`. AT2
  str. 30 to ispravlja u `open_set = set()` i `open_set.add(...)`.
