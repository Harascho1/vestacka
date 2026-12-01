"""Lab vežba 3 – Zadatak 3: udaljenosti od čvora

Za usmereni graf i početni čvor S vraća niz parova (čvor, udaljenost od S).
Udaljenost je broj grana na najkraćem putu.

Izmena breadth_first_search sa vežbi: nema ciljnog čvora, pa se obilazi ceo
deo grafa dostupan iz S. Umesto skupa posećenih čvorova i prethodnika čuva se
rečnik udaljenosti. Čvor je posećen ako ima upisanu udaljenost, a udaljenost
sledbenika je udaljenost obrađenog čvora plus 1. Obilazak po širini prvi put
stiže do svakog čvora najkraćim putem.

Čvorovi do kojih ne postoji put iz S nemaju udaljenost, pa nisu u rezultatu.
"""

import queue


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
    print(udaljenosti(graf, "A"))
    # očekivano: [('A', 0), ('B', 1), ('C', 1), ('D', 2), ('E', 2), ('F', 2),
    #             ('G', 2), ('H', 3), ('I', 3), ('J', 3)]
    print(udaljenosti(graf, "E"))
    # očekivano: [('E', 0), ('G', 1), ('I', 1), ('J', 2)]
