"""Lab vežba 3 – Zadatak 5: broj disjunktnih podgrafova

Vraća broj disjunktnih podgrafova (komponenti povezanosti) neusmerenog
grafa.

Tekst dozvoljava više poziva algoritma obilaska. breadth_first_search sa
vežbi je promenjen tako da nema ciljnog čvora: obilazi sve do čega se može
stići iz polaznog čvora i vraća skup posećenih čvorova. To je jedan
podgraf. Glavna funkcija pokreće obilazak iz svakog čvora koji još nije
posećen i broji koliko puta ga je pokrenula.
"""

import queue


def obilazak_po_sirini(graph, start):
    queue_nodes = queue.Queue(len(graph))
    visited = set()
    visited.add(start)
    queue_nodes.put(start)
    while not queue_nodes.empty():
        node = queue_nodes.get()
        for dest in graph[node]:
            if dest not in visited:
                visited.add(dest)
                queue_nodes.put(dest)
    return frozenset(visited)


def broj_podgrafova(graph):
    posecen = frozenset()
    broj = 0
    for node in graph:
        if node not in posecen:
            posecen = posecen | obilazak_po_sirini(graph, node)
            broj += 1
    return broj


if __name__ == "__main__":
    graf = {
        "A": ["B", "C"],
        "B": ["A", "C"],
        "C": ["A", "B", "D"],
        "D": ["C"],
        "E": ["F"],
        "F": ["E"],
        "G": [],
    }
    print(broj_podgrafova(graf))
    # očekivano: 3   ({A, B, C, D}, {E, F}, {G})

    povezan = {
        "A": ["B"],
        "B": ["A", "C"],
        "C": ["B"],
    }
    print(broj_podgrafova(povezan))
    # očekivano: 1
