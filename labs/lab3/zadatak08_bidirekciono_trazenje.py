"""Lab vežba 3 – Zadatak 8: bidirekciono traženje

Vraća put između polaznog i ciljnog čvora neusmerenog grafa. Traženje po
širini kreće istovremeno od polaznog i od ciljnog čvora i završava se kad se
pronađe prvi zajednički čvor.

Izmena breadth_first_search sa vežbi: postoje dva reda i dva rečnika
prethodnika, jedan za traženje od starta i jedan za traženje od cilja. Dva
traženja se smenjuju i svako u svom koraku obradi po jedan čvor. Rečnik
prethodnika ujedno služi kao skup posećenih čvorova. Kad jedno traženje
otkrije čvor koji je drugo već posetilo, to je zajednički čvor.

Put se sastavlja iz dva dela. Prvi deo ide od starta do zajedničkog čvora
preko prethodnika iz prvog traženja. Drugi deo ide od zajedničkog čvora do
cilja preko prethodnika iz drugog traženja.
"""

import queue


def bidirekciono_trazenje(graph, start, end):
    if start == end:
        path = list()
        path.append(start)
        return path
    queue_start = queue.Queue(len(graph))
    queue_end = queue.Queue(len(graph))
    prev_start = dict()
    prev_end = dict()
    prev_start[start] = None
    prev_end[end] = None
    queue_start.put(start)
    queue_end.put(end)
    smerovi = (
        (queue_start, prev_start, prev_end),
        (queue_end, prev_end, prev_start),
    )

    found_dest = False
    zajednicki = None
    korak = 0
    while (not found_dest) and (not queue_start.empty()) and (not queue_end.empty()):
        queue_nodes, prev_nodes, prev_drugog = smerovi[korak % 2]
        node = queue_nodes.get()
        for dest in graph[node]:
            if dest not in prev_nodes:
                prev_nodes[dest] = node
                if dest in prev_drugog:
                    found_dest = True
                    zajednicki = dest
                    break
                queue_nodes.put(dest)
        korak += 1

    path = list()
    if found_dest:
        path.append(zajednicki)
        prev = prev_start[zajednicki]
        while prev is not None:
            path.append(prev)
            prev = prev_start[prev]
        path.reverse()
        prev = prev_end[zajednicki]
        while prev is not None:
            path.append(prev)
            prev = prev_end[prev]
    return path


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
    print(bidirekciono_trazenje(graf, "A", "J"))
    # očekivano: ['A', 'C', 'F', 'J']
    print(bidirekciono_trazenje(graf, "H", "J"))
    # očekivano: ['H', 'D', 'B', 'E', 'G', 'J']
    print(bidirekciono_trazenje({"A": ["B"], "B": ["A"], "C": []}, "A", "C"))
    # očekivano: []
