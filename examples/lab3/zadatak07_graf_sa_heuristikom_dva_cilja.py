"""Lab vežba 3 – Zadatak 7: graf sa heuristikom za dva ciljna čvora

Na osnovu neusmerenog grafa i ciljnih čvorova G1 i G2 formira graf sa
heuristikom u formatu sa vežbi: {čvor: (heuristika, [sledbenici])}.

Heuristika čvora C je udaljenost C do bližeg od čvorova G1 i G2, tj. broj
grana na najkraćem putu.

Tekst dozvoljava najviše dva poziva prilagođenog obilaska, a ovde je
dovoljan jedan. Obilazak po širini kreće istovremeno iz oba cilja, jer su
G1 i G2 na početku zajedno u redu sa udaljenošću 0. Obilazak prvi put stiže
do svakog čvora iz bližeg cilja, pa je upisana udaljenost baš udaljenost do
bližeg cilja.

Čvor iz koga se ne može stići ni do jednog cilja dobija float("inf").
"""

import queue


def graf_sa_heuristikom_dva_cilja(graph, goal1, goal2):
    queue_nodes = queue.Queue(len(graph))
    udaljenost = dict()
    udaljenost[goal1] = 0
    udaljenost[goal2] = 0
    queue_nodes.put(goal1)
    if goal2 != goal1:
        queue_nodes.put(goal2)
    while not queue_nodes.empty():
        node = queue_nodes.get()
        for dest in graph[node]:
            if dest not in udaljenost:
                udaljenost[dest] = udaljenost[node] + 1
                queue_nodes.put(dest)
    return {
        node: (udaljenost.get(node, float("inf")), list(graph[node]))
        for node in graph
    }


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
    for cvor, vrednost in graf_sa_heuristikom_dva_cilja(graf, "H", "J").items():
        print(cvor, vrednost)
    # očekivano:
    # A (3, ['B', 'C'])
    # B (2, ['A', 'D', 'E'])
    # C (2, ['A', 'F', 'G'])
    # D (1, ['B', 'H'])
    # E (2, ['B', 'G', 'I'])
    # F (1, ['C', 'J'])
    # G (1, ['C', 'E', 'J'])
    # H (0, ['D'])
    # I (1, ['E', 'J'])
    # J (0, ['F', 'G', 'I'])
