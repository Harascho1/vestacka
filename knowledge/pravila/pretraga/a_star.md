# A* (AT2)

Na vežbama postoje dve verzije: nad grafom (AT2 str. 8–11) i nad prostorom stanja, za problem
konja (AT2 str. 30–35). Piše se ona koja odgovara zadatku, **red po red**.

Kod koji se pokreće: [A* nad grafom](../../../examples/vezbe/at2/primer01_a_star.py) (oba grafa sa
slajdova, uz primer izjednačenja koje daje različit put od pokretanja do pokretanja) i
[problem konja](../../../examples/vezbe/at2/primer02_konj.py).

## A* nad grafom (AT2 str. 8–11)

Format grafa: `{čvor: (h, [(sledbenik, cena), ...])}` (AT2 str. 6). Od slajda se razlikuje samo
početak `open_set` ([zamene.md](../zamene.md#odluke)).

```python
def a_star(graf, start, end):
    found_end = False
    open_set = set()
    open_set.add(start)
    closed_set = set()
    g = {}
    prev_nodes = {}
    g[start] = 0
    prev_nodes[start] = None
    while len(open_set) > 0 and (not found_end):
        node = None
        for next_node in open_set:
            if node is None or g[next_node] + graf[next_node][0] < g[node] + graf[node][0]:
                node = next_node
        if node == end:
            found_end = True
            break
        for (m, cost) in graf[node][1]:
            if m not in open_set and m not in closed_set:
                open_set.add(m)
                prev_nodes[m] = node
                g[m] = g[node] + cost
            else:
                if g[m] > g[node] + cost:
                    g[m] = g[node] + cost
                    prev_nodes[m] = node
                    if m in closed_set:
                        closed_set.remove(m)
                        open_set.add(m)
        open_set.remove(node)
        closed_set.add(node)
    path = []
    if found_end:
        prev = end
        while prev_nodes[prev] is not None:
            path.append(prev)
            prev = prev_nodes[prev]
        path.append(start)
        path.reverse()
    return path
```

## A* nad prostorom stanja (AT2 str. 30–33)

Razlike od verzije nad grafom:

| Deo | Nad grafom | Nad stanjima |
|---|---|---|
| potpis | `a_star(graf, start, end)` | `a_star(start, tabla)`, uz argumente koje zadatak traži |
| heuristika | `graf[next_node][0]` | `h_function(next_node)` |
| provera cilja | `node == end` | uslov nad stanjem; u lab 4 `cilj(node, ...)` `[L4]` |
| sledbenici | `for (m, cost) in graf[node][1]:` | `for destination in get_destination(node, tabla):` (u lab 4 `nova_stanja`) |
| cena grane | `cost` | broj (`g[node] + 3` za konja; u lab 4 obično `+ 1`) |
| građenje puta | od `prev = end` | od `node` (cilj nije unapred poznat) |

```python
    path = []
    if found_end:
        while prev_nodes[node] is not None:
            path.append(node)
            node = prev_nodes[node]
        path.append(start)
        path.reverse()
    return path
```

## Pravila

- **Imena** su iz AT2, a ne iz AT1: `graf` (ne `graph`), `found_end` (ne `found_dest`), `g`,
  `open_set`, `closed_set`, `next_node`, `m`, `cost`, `destination`. Prazni rečnici i lista su
  `{}` i `[]`, kao u AT2.
- **Čvor sa najmanjim `g + h` bira se petljom** kroz `open_set`, sa `node is None or ...`. Ne
  piše se `min(open_set, key=...)` ni red sa prioritetom.
- Uslov petlje je `while len(open_set) > 0 and (not found_end):`.
- `open_set` se pravi kao `set()`, pa `open_set.add(start)`. Ne piše se `set(start)`.
- Ponovno otvaranje čvora (`closed_set.remove(m)`, `open_set.add(m)`) se ne izostavlja, jer je deo
  algoritma sa vežbi (AT2 str. 10, označeno sa „!!!”).
- **Izjednačenje kod stanja (odluka).** Skup nema redosled, a redosled obilaska skupa stringova i
  tuple-ova se menja od pokretanja do pokretanja. Kad dva stanja imaju isto `g + h`, petlja sa
  vežbi uzima ono na koje prvo naiđe, pa rezultat nije uvek isti. Zato se u istoj petlji porede
  parovi `(g + h, stanje)`:

```python
        for next_node in open_set:
            if node is None or ((g[next_node] + h_function(next_node), next_node)
                                < (g[node] + h_function(node), node)):
                node = next_node
```

- Heuristika je funkcija `h_function`. Sme da dobije dodatne argumente koje zadatak traži,
  npr. `h_function(node, end)` (`[L3]`: dozvoljeno je dodati argumente).
