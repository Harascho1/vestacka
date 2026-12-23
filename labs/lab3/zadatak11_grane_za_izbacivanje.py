"""Lab vežba 3 – Zadatak 11: grane koje se mogu izbaciti

Vraća listu grana koje se mogu izbaciti iz povezanog neusmerenog grafa, a da
graf ostane povezan.

Obilazak po širini iz bilo kog čvora formira razapinjuće stablo. Svaki čvor
je otkriven preko tačno jedne grane, a te grane povezuju sve čvorove. Sve
ostale grane su višak i mogu se izbaciti zajedno.

Izmena breadth_first_search sa vežbi: nema ciljnog čvora i pamti se i skup
obrađenih čvorova. Za vreme obrade čvora `node` grana do `dest` je višak ako
je `dest` već otkriven, a još nije obrađen. Takva grana nije grana stabla
(`dest` je otkriven preko druge grane). Pošto drugi kraj još nije obrađen,
grana se upisuje samo jednom. Grana do roditelja se preskače, jer je
roditelj već obrađen.
"""

import queue


def grane_za_izbacivanje(graph):
    start = next(iter(graph))
    queue_nodes = queue.Queue(len(graph))
    visited = set()
    visited.add(start)
    obradjeni = set()
    grane = []
    queue_nodes.put(start)
    while not queue_nodes.empty():
        node = queue_nodes.get()
        obradjeni.add(node)
        for dest in graph[node]:
            if dest not in visited:
                visited.add(dest)
                queue_nodes.put(dest)
            elif dest not in obradjeni:
                grane.append((node, dest))
    return grane


if __name__ == "__main__":
    # Neusmeren graf (graph_simple sa vežbi, grane u oba smera).
    # 10 čvorova i 12 grana: stablo ima 9 grana, pa se 3 mogu izbaciti.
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
    print(grane_za_izbacivanje(graf))
    # očekivano: [('E', 'G'), ('G', 'J'), ('I', 'J')]

    stablo = {"A": ["B", "C"], "B": ["A"], "C": ["A"]}
    print(grane_za_izbacivanje(stablo))
    # očekivano: []   (graf je već stablo)
