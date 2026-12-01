"""Računske vežbe AT1 – Primer 2: traženje po dubini

Funkcija depth_first_search sa vežbi (AT1 str. 24–26), sa grafom i pozivom sa
str. 27. Na ilustraciji (str. 34) put od A do J je (A B E G J).

Sledbenici se stavljaju na stek u obrnutom redu (`reversed(graph[node])`), pa
se skidaju redom kojim su navedeni u grafu. Na slajdu je obična verzija
(`for dest in graph[node]:`) ostavljena u komentaru.

Napomena: `dest is end` je zamenjeno sa `dest == end`, a `process(node)` je
izostavljen, kao u knowledge/pravila/pretraga/kostur.md.

Pravila: knowledge/pravila/pretraga/varijante.md (Dubina)
"""

import queue


def depth_first_search(graph, start, end):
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
        for dest in reversed(graph[node]):
            if dest not in visited:
                prev_nodes[dest] = node
                if dest == end:
                    found_dest = True
                    break
                visited.add(dest)
                stack_nodes.put(dest)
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
    path = depth_first_search(graph_simple, "A", "J")
    print(path)
    # očekivano: ['A', 'B', 'E', 'G', 'J']
