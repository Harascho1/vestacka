"""Lab vežba 3 – Zadatak 10: put kroz zadati čvor

Vraća put u neusmerenom grafu od čvora `start` do čvora `end` koji prolazi
kroz čvor `via`. Ako takav put ne postoji, vraća praznu listu.

Tekst ne dozvoljava više poziva obilaska, pa se rešava jednim obilaskom.
Izmena breadth_first_search sa vežbi:
- red čuva puteve, a umesto skupa posećenih čvorova proverava se da li je
  čvor već na putu (čvor se ne ponavlja unutar puta),
- cilj nije samo čvor `end`, već put koji se završava u `end` i sadrži
  `via`,
- put koji je stigao do `end` bez `via` se odbacuje. Ne može se nastaviti,
  jer bi se `end` ponovio na putu.

Pošto se ide po širini, vraća se najkraći takav put.
"""

import queue


def put_preko_cvora(graph, start, end, via):
    queue_paths = queue.Queue()
    queue_paths.put([start])
    found_dest = False
    while (not found_dest) and (not queue_paths.empty()):
        path = queue_paths.get()
        if path[-1] == end:
            if via in path:
                found_dest = True
        else:
            for dest in graph[path[-1]]:
                if dest not in path:
                    queue_paths.put(path + [dest])
    return path if found_dest else list()


if __name__ == "__main__":
    # Neusmeren graf (graph_simple sa vežbi, grane u oba smera).
    graf = {
        "A": ["B", "C"],
        "B": ["A", "D", "E"],
        "C": ["A", "F", "G"],
        "D": ["B", "H"],
        "E": ["B", "G", "I"],
        "F": ["C", "J"],
        "G": ["C", "E", "J"],
        "H": ["D"],
        "I": ["E", "J"],
        "J": ["F", "G", "I"],
    }
    print(put_preko_cvora(graf, "A", "J", "E"))
    # očekivano: ['A', 'B', 'E', 'G', 'J']
    print(put_preko_cvora(graf, "A", "J", "I"))
    # očekivano: ['A', 'B', 'E', 'I', 'J']
    print(put_preko_cvora(graf, "A", "J", "D"))
    # očekivano: []   (iz D se dalje može samo nazad u B ili u H)
