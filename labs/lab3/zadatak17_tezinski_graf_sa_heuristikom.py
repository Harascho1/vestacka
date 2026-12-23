"""Lab vežba 3 – Zadatak 17: težinski graf sa heuristikom

Na osnovu težinskog neusmerenog grafa i ciljnog čvora G formira težinski
graf sa heuristikom, u formatu koji koristi a_star sa vežbi:
{čvor: (heuristika, [(sledbenik, cena), ...])}.

Ulazni graf je u formatu {čvor: [(sledbenik, cena), ...]}.

Heuristika čvora C je dužina najkraćeg puta od C do G (zbir cena grana).
Graf je neusmeren, pa je dovoljno jedno traženje sa uniformnom cenom koje
kreće iz G. To je traženje po širini u kome red nije FIFO, nego red sa
prioritetom (queue.PriorityQueue, kao kod best_first_search) uređen po
ceni puta g. Kad se čvor prvi put izvadi iz reda, njegova cena je
najmanja moguća i on se više ne obrađuje.

Čvor iz koga se ne može stići do G dobija float("inf").
"""

import queue


def tezinski_graf_sa_heuristikom(graph, goal):
    priority_queue = queue.PriorityQueue()
    g = {}
    g[goal] = 0
    obradjeni = set()
    priority_queue.put((0, goal))
    while not priority_queue.empty():
        cena, node = priority_queue.get()
        if node in obradjeni:
            continue
        obradjeni.add(node)
        for dest, cost in graph[node]:
            if dest not in g or cena + cost < g[dest]:
                g[dest] = cena + cost
                priority_queue.put((g[dest], dest))
    return {
        node: (g.get(node, float("inf")), list(graph[node]))
        for node in graph
    }


if __name__ == "__main__":
    # Graf iz primera za A* sa vežbi, ali neusmeren i bez heuristika.
    graf = {
        "A": [("B", 4), ("C", 6)],
        "B": [("A", 4), ("D", 4), ("E", 2)],
        "C": [("A", 6), ("G", 4), ("F", 6)],
        "D": [("B", 4), ("H", 4)],
        "E": [("B", 2), ("G", 5), ("I", 5)],
        "F": [("C", 6), ("J", 4)],
        "G": [("C", 4), ("E", 5), ("J", 5)],
        "H": [("D", 4)],
        "I": [("E", 5), ("J", 3)],
        "J": [("F", 4), ("G", 5), ("I", 3)],
    }
    for cvor, vrednost in tezinski_graf_sa_heuristikom(graf, "J").items():
        print(cvor, vrednost)
    # očekivano:
    # A (14, [('B', 4), ('C', 6)])
    # B (10, [('A', 4), ('D', 4), ('E', 2)])
    # C (9, [('A', 6), ('G', 4), ('F', 6)])
    # D (14, [('B', 4), ('H', 4)])
    # E (8, [('B', 2), ('G', 5), ('I', 5)])
    # F (4, [('C', 6), ('J', 4)])
    # G (5, [('C', 4), ('E', 5), ('J', 5)])
    # H (18, [('D', 4)])
    # I (3, [('E', 5), ('J', 3)])
    # J (0, [('F', 4), ('G', 5), ('I', 3)])
