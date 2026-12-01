"""Lab vežba 3 – Zadatak 19: ciklični put kroz S i M

Za usmereni graf vraća ciklični put koji počinje i završava se u čvoru S,
prolazi kroz čvor M i ni kroz jedan čvor ne prolazi dva puta (osim S, koji
je i početak i kraj). Ako takav put nije pronađen, vraća praznu listu.

Tekst dozvoljava najviše dva poziva prilagođenog obilaska.
breadth_first_search sa vežbi dobija novi argument, skup zabranjenih
čvorova kroz koje put ne sme da prođe:
1. poziv: put S -> M,
2. poziv: put M -> S bez unutrašnjih čvorova prvog dela.
Rezultat je spoj ta dva dela.

Prvi poziv vraća najkraći put S -> M, pa zauzima što manje čvorova. Ipak,
uz samo dva poziva rešenje nije uvek pronađeno. Moguće je da povratak u S
postoji samo uz neki duži prvi deo.
"""

import queue


def breadth_first_search(graph, start, end, zabranjeni):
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
            if dest not in visited and dest not in zabranjeni:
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


def ciklus_preko_cvora(graph, s, m):
    prvi = breadth_first_search(graph, s, m, frozenset())
    if not prvi:
        return []
    drugi = breadth_first_search(graph, m, s, frozenset(prvi[1:-1]))
    if not drugi:
        return []
    return prvi + drugi[1:]


if __name__ == "__main__":
    graf = {
        "A": ["B", "C"],
        "B": ["D"],
        "C": ["A"],
        "D": ["E", "B"],
        "E": ["A"],
        "F": ["A"],
    }
    print(ciklus_preko_cvora(graf, "A", "D"))
    # očekivano: ['A', 'B', 'D', 'E', 'A']
    print(ciklus_preko_cvora(graf, "A", "C"))
    # očekivano: ['A', 'C', 'A']
    print(ciklus_preko_cvora(graf, "F", "A"))
    # očekivano: []   (nijedna grana ne vodi u F, pa se u F ne može vratiti)
