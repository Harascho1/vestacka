"""Lab vežba 3 – Zadatak 18: najudaljeniji čvorovi

Za usmereni graf i čvor S vraća listu čvorova koji su najudaljeniji od S.
Udaljenost je broj grana na najkraćem putu.

Izmena breadth_first_search sa vežbi: nema ciljnog čvora, a umesto
prethodnika pamti se udaljenost svakog čvora (udaljenost obrađenog čvora
plus 1). Obilazak po širini prvi put stiže do svakog čvora najkraćim
putem. Na kraju se izdvajaju čvorovi sa najvećom udaljenošću.

Čvorovi do kojih se iz S ne može stići se ne razmatraju.
"""

import queue


def najudaljeniji_cvorovi(graph, start):
    queue_nodes = queue.Queue(len(graph))
    udaljenost = dict()
    udaljenost[start] = 0
    queue_nodes.put(start)
    while not queue_nodes.empty():
        node = queue_nodes.get()
        for dest in graph[node]:
            if dest not in udaljenost:
                udaljenost[dest] = udaljenost[node] + 1
                queue_nodes.put(dest)
    najveca = max(udaljenost.values())
    return [node for node, d in udaljenost.items() if d == najveca]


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
    print(najudaljeniji_cvorovi(graf, "A"))
    # očekivano: ['H', 'I', 'J']   (udaljenost 3)
    print(najudaljeniji_cvorovi(graf, "C"))
    # očekivano: ['J']   (udaljenost 2)
    print(najudaljeniji_cvorovi(graf, "H"))
    # očekivano: ['H']   (iz H nema grana)
