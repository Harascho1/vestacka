"""Lab vežba 3 – Zadatak 6: stablo traženja

Formira stablo traženja za zadati graf i polazni čvor. Izabran je algoritam
traženja po širini.

Po tekstu vežbe svaki put u stablu odgovara jednom putu u grafu, a unutar
puta se čvor ne ponavlja. Isti čvor grafa zato može da se pojavi u više
grana stabla. Izmena breadth_first_search sa vežbi:
- red čuva par (put, podstablo poslednjeg čvora na putu),
- umesto skupa posećenih čvorova proverava se da li je čvor već na putu,
- nema ciljnog čvora, obilazi se celo stablo.

Stablo je ugnježden rečnik {čvor: {dete: {...}, ...}}. List ima prazan
rečnik.
"""

import queue


def stablo_trazenja(graph, start):
    stablo = {start: {}}
    queue_paths = queue.Queue()
    queue_paths.put(([start], stablo[start]))
    while not queue_paths.empty():
        path, podstablo = queue_paths.get()
        for dest in graph[path[-1]]:
            if dest not in path:
                podstablo[dest] = {}
                queue_paths.put((path + [dest], podstablo[dest]))
    return stablo


if __name__ == "__main__":
    # Usmereni graf sa računskih vežbi (graph_simple).
    graf = {
        "A": ["B", "C"],
        "B": ["D", "E"],
        "C": ["F", "G"],
        "D": ["H"],
        "E": ["G", "I"],
        "F": ["J"],
        "G": ["J"],
        "H": [],
        "I": ["J"],
        "J": [],
    }
    print(stablo_trazenja(graf, "A"))
    # očekivano:
    # {'A': {'B': {'D': {'H': {}}, 'E': {'G': {'J': {}}, 'I': {'J': {}}}},
    #        'C': {'F': {'J': {}}, 'G': {'J': {}}}}}

    # Neusmeren trougao: ponavljanje unutar puta je zabranjeno, između
    # različitih grana nije.
    trougao = {
        "A": ["B", "C"],
        "B": ["A", "C"],
        "C": ["A", "B"],
    }
    print(stablo_trazenja(trougao, "A"))
    # očekivano: {'A': {'B': {'C': {}}, 'C': {'B': {}}}}
