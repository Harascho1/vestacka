"""Računske vežbe AT1 – Primer 1: traženje po širini

Funkcija breadth_first_search sa vežbi (AT1 str. 9–11), sa grafom i pozivom sa
str. 12. Na ilustraciji (str. 19) put od A do J je (A C F J).

Napomena: od slajda se razlikuje samo po pravilima repozitorijuma. `dest is end`
je zamenjeno sa `dest == end`, a `process(node)` je izostavljen jer je to mesto
za ispis.

Pravila, red po red: knowledge/pravila/pretraga/kostur.md
"""

import queue


def breadth_first_search(graph, start, end):
    if start == end:
        path = list()
        path.append(start)
        return path
    queue_nodes = queue.Queue(len(graph))
    visited = set()
    prev_nodes = dict()
    prev_nodes[start] = None
    visited.add(start)
    queue_nodes.put(start)
    found_dest = False
    while (not found_dest) and (not queue_nodes.empty()):
        node = queue_nodes.get()
        for dest in graph[node]:
            if dest not in visited:
                prev_nodes[dest] = node
                if dest == end:
                    found_dest = True
                    break
                visited.add(dest)
                queue_nodes.put(dest)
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
    path = breadth_first_search(graph_simple, "A", "J")
    print(path)
    # očekivano: ['A', 'C', 'F', 'J']
