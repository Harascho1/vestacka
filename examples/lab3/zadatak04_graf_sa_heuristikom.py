"""Lab vežba 3 – Zadatak 4: neusmereni graf sa heuristikom

Na osnovu neusmerenog grafa i ciljnog čvora G formira graf sa heuristikom.
Rezultat je u formatu koji koriste hill_climbing_search i best_first_search
sa vežbi: {čvor: (heuristika, [sledbenici])}.

Heuristika čvora C je udaljenost C od G, tj. broj grana na najkraćem putu.
Graf je neusmeren, pa je udaljenost od C do G jednaka udaljenosti od G do C.
Zato je dovoljan jedan obilazak po širini koji kreće iz G. Udaljenost
sledbenika je udaljenost obrađenog čvora plus 1.

Čvor iz koga se ne može stići do G dobija beskonačnu heuristiku,
float("inf").
"""

import queue


def graf_sa_heuristikom(graph, goal):
    queue_nodes = queue.Queue(len(graph))
    udaljenost = dict()
    udaljenost[goal] = 0
    queue_nodes.put(goal)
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
    for cvor, vrednost in graf_sa_heuristikom(graf, "J").items():
        print(cvor, vrednost)
    # očekivano:
    # A (3, ['B', 'C'])
    # B (3, ['A', 'D', 'E'])
    # C (2, ['A', 'F', 'G'])
    # D (4, ['B', 'H'])
    # E (2, ['B', 'G', 'I'])
    # F (1, ['C', 'J'])
    # G (1, ['C', 'E', 'J'])
    # H (5, ['D'])
    # I (1, ['E', 'J'])
    # J (0, ['F', 'G', 'I'])
