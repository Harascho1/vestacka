# Dubina, planinarenje, prvo-najbolji (AT1)

Sve tri funkcije imaju početak i kraj kao `breadth_first_search` ([kostur.md](kostur.md)).
Ovde su samo delovi koji se razlikuju. Bira se algoritam čija je struktura potrebna u zadatku,
pa se piše njegova verzija, a ne širina sa izmenama.

| Algoritam | Struktura | Ime | Graf | Izvor |
|---|---|---|---|---|
| širina | `queue.Queue(len(graph))` | `queue_nodes` | `{čvor: [sledbenici]}` | AT1 str. 9–11 |
| dubina | `queue.LifoQueue(len(graph))` | `stack_nodes` | `{čvor: [sledbenici]}` | AT1 str. 24–26 |
| planinarenje | `queue.LifoQueue(len(graph))` | `stack_nodes` | `{čvor: (h, [sledbenici])}` | AT1 str. 41–43 |
| prvo-najbolji | `queue.PriorityQueue(len(graph))` | `priority_queue` | `{čvor: (h, [sledbenici])}` | AT1 str. 56–58 |

- Za red, stek i red sa prioritetom koristi se **samo** modul `queue`. Ne koriste se
  `collections.deque`, lista kao stek (`append`/`pop`) ni `heapq`.

Kod koji se pokreće, sa grafom i pozivom sa slajda:
[dubina](../../../examples/vezbe/at1/primer02_depth_first_search.py),
[planinarenje](../../../examples/vezbe/at1/primer03_hill_climbing_search.py),
[prvo-najbolji](../../../examples/vezbe/at1/primer04_best_first_search.py).

## Dubina (AT1 str. 24–26)

```python
    stack_nodes = queue.LifoQueue(len(graph))
    ...
    stack_nodes.put(start)
    found_dest = False
    while (not found_dest) and (not stack_nodes.empty()):
        node = stack_nodes.get()
        for dest in reversed(graph[node]):
            if dest not in visited:
                prev_nodes[dest] = node
                if dest == end:
                    found_dest = True
                    break
                visited.add(dest)
                stack_nodes.put(dest)
```

- Sledbenici se stavljaju na stek u **obrnutom** redu, `for dest in reversed(graph[node]):`, da bi
  se skidali redom kojim su navedeni u grafu (AT1 str. 25).
- Dubina je iterativna, sa stekom. Rekurzivna dubina se ne piše (`[F5]`).

## Planinarenje (AT1 str. 41–43)

```python
    while (not found_dest) and (not stack_nodes.empty()):
        node = stack_nodes.get()
        destinations = list()
        for dest in graph[node][1]:
            element = (graph[dest][0], dest)
            destinations.append(element)
        for dest_heur in sorted(destinations, reverse=True):
            if dest_heur[1] not in visited:
                prev_nodes[dest_heur[1]] = node
                if dest_heur[1] == end:
                    found_dest = True
                    break
                visited.add(dest_heur[1])
                stack_nodes.put(dest_heur[1])
```

- Sledbenici su u `graph[node][1]`, a heuristika čvora u `graph[čvor][0]`.
- Pravi se lista `destinations` parova `(heuristika, čvor)`, pa se obilazi
  `sorted(destinations, reverse=True)`. Najveća heuristika ide prva na stek, pa se najmanja
  prva skida.
- Ne piše se `sorted(graph[node][1], key=lambda d: graph[d][0], reverse=True)`. Ne koristi se
  `.sort()` (`[F4]`).
- Čvor iz para se čita kao `dest_heur[1]`, a ne raspakivanjem.

## Prvo-najbolji (AT1 str. 56–58)

```python
    priority_queue = queue.PriorityQueue(len(graph))
    ...
    priority_queue.put((graph[start][0], start))
    found_dest = False
    while (not found_dest) and (not priority_queue.empty()):
        node = priority_queue.get()
        for dest in graph[node[1]][1]:
            if dest not in visited:
                prev_nodes[dest] = node[1]
                if dest == end:
                    found_dest = True
                    break
                visited.add(dest)
                priority_queue.put((graph[dest][0], dest))
```

- U red se stavlja par `(heuristika, čvor)`. `node` je ceo par, a čvor je `node[1]`.
- Red poredi parove redom po elementima, pa kod jednake heuristike poredi čvorove. Zato čvor
  (stanje) mora biti uporediv: string ili tuple, a ne rečnik.
