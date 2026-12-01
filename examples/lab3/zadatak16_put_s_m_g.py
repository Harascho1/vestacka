"""Lab vežba 3 – Zadatak 16: put od S do G preko M

Za usmereni graf vraća put od čvora S do čvora G koji prolazi kroz čvor M i
ni kroz jedan čvor ne prolazi dva puta. Ako takav put nije pronađen, vraća
praznu listu.

Tekst dozvoljava najviše dva poziva prilagođenog obilaska.
breadth_first_search sa vežbi dobija novi argument, skup zabranjenih
čvorova kroz koje put ne sme da prođe:
1. poziv: put S -> M bez čvora G (G sme da bude samo na kraju celog puta),
2. poziv: put M -> G bez čvorova prvog dela (osim M).
Rezultat je spoj ta dva dela.

Prvi poziv vraća najkraći put S -> M, pa zauzima što manje čvorova. Ipak,
uz samo dva poziva rešenje nije uvek pronađeno. Moguće je da drugi deo
postoji samo uz neki duži prvi deo.
"""

import queue


def breadth_first_search(graph, start, end, zabranjeni):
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


def put_s_m_g(graph, s, m, g):
    prvi = breadth_first_search(graph, s, m, frozenset([g]))
    if not prvi:
        return []
    drugi = breadth_first_search(graph, m, g, frozenset(prvi[:-1]))
    if not drugi:
        return []
    return prvi + drugi[1:]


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
    print(put_s_m_g(graf, "A", "E", "J"))
    # očekivano: ['A', 'B', 'E', 'G', 'J']
    print(put_s_m_g(graf, "A", "D", "J"))
    # očekivano: []   (iz D se stiže samo do H)

    # Najkraći put S -> M ide kroz G, pa se G mora zabraniti u prvom pozivu.
    zamka = {
        "S": ["G", "A"],
        "G": ["M"],
        "A": ["M"],
        "M": ["G"],
    }
    print(put_s_m_g(zamka, "S", "M", "G"))
    # očekivano: ['S', 'A', 'M', 'G']
