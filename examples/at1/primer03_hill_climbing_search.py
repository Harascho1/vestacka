"""Računske vežbe AT1 – Primer 3: traženje planinarenjem

Funkcija hill_climbing_search sa vežbi (AT1 str. 41–43), sa grafom sa
heuristikom i pozivom sa str. 44. Na ilustraciji (str. 51) put od A do J je
(A B E I J).

Graf je oblika {čvor: (h, [sledbenici])}. Sledbenici se uređuju po heuristici
opadajuće, pa sledbenik sa najmanjom heuristikom prvi silazi sa steka.

Napomena: `dest_heur[1] is end` je zamenjeno sa `dest_heur[1] == end`, a
`process(node)` je izostavljen, kao u knowledge/pravila/pretraga/kostur.md.

Pravila: knowledge/pravila/pretraga/varijante.md (Planinarenje)
"""

import queue


def hill_climbing_search(graph, start, end):
    if start == end:
        path = list()
        path.append(start)
        return path
    stack_nodes = queue.LifoQueue(len(graph))
    visited = set()
    prev_nodes = dict()
    prev_nodes[start] = None
    visited.add(start)
    stack_nodes.put(start)
    found_dest = False
    while (not found_dest) and (not stack_nodes.empty()):
        node = stack_nodes.get()
        destinations = list()
        for dest in graph[node][1]:
            element = (graph[dest][0], dest)
            destinations.append(element)
        for dest_heur in sorted(destinations, reverse=True):
            if dest_heur[1] not in visited:
                prev_nodes[dest_heur[1]] = node
                if dest_heur[1] == end:
                    found_dest = True
                    break
                visited.add(dest_heur[1])
                stack_nodes.put(dest_heur[1])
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
    path = hill_climbing_search(graph_simple, "A", "J")
    print(path)
    # očekivano: ['A', 'B', 'E', 'I', 'J']
