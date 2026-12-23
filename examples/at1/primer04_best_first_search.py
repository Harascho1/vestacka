"""Računske vežbe AT1 – Primer 4: traženje prvo-najbolji

Funkcija best_first_search sa vežbi (AT1 str. 56–58), sa grafom sa heuristikom
i pozivom sa str. 59. Na ilustraciji (str. 66) put od A do J je (A C F J).

U red sa prioritetom ide par (heuristika, čvor), pa se uvek obrađuje čvor sa
najmanjom heuristikom među svim otvorenim, a ne samo među sledbenicima.

Napomena: `dest is end` je zamenjeno sa `dest == end`, a `process(node[1])` je
izostavljen, kao u knowledge/pravila/pretraga/kostur.md.

Pravila: knowledge/pravila/pretraga/varijante.md (Prvo-najbolji)
"""

import queue


def best_first_search(graph, start, end):
    if start == end:
        path = list()
        path.append(start)
        return path
    priority_queue = queue.PriorityQueue(len(graph))
    visited = set()
    prev_nodes = dict()
    prev_nodes[start] = None
    visited.add(start)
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
    path = list()
    if found_dest:
        path.append(end)
        prev = prev_nodes[end]
        while prev is not None:
            path.append(prev)
            prev = prev_nodes[prev]
        path.reverse()
    return path


if __name__ == "__main__":
    graph_simple = {
        "A": (9, ["B", "C"]),
        "B": (6, ["D", "E"]),
        "C": (7, ["F", "G"]),
        "D": (4, ["H"]),
        "E": (8, ["G", "I"]),
        "F": (3, ["J"]),
        "G": (4, ["J"]),
        "H": (4, []),
        "I": (3, ["J"]),
        "J": (0, []),
    }
    path = best_first_search(graph_simple, "A", "J")
    print(path)
    # očekivano: ['A', 'C', 'F', 'J']
