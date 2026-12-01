"""Lab vežba 3 – Zadatak 2: broj disjunktnih puteva

Vraća broj disjunktnih puteva između dva zadata čvora. Disjunktni putevi
nemaju zajedničkih čvorova osim početnog i krajnjeg.

Tekst dozvoljava više poziva algoritma obilaska. breadth_first_search sa
vežbi dobija dva nova argumenta: skup zabranjenih čvorova i skup zabranjenih
grana. Posle svakog pronađenog puta njegovi unutrašnji čvorovi postaju
zabranjeni, pa ih sledeći put ne može koristiti. Zabranjuju se i grane tog
puta. To je potrebno za put koji je samo grana start -> end: on nema
unutrašnjih čvorova i inače bi se pronalazio iznova. Brojanje se završava
kad pretraga ne nađe novi put.

Rešenje nije optimalno, što tekst dozvoljava. Prvi pronađeni put može da
zauzme čvorove koji bi omogućili više puteva.
"""

import queue
from itertools import pairwise


def breadth_first_search(graph, start, end, zabranjeni_cvorovi, zabranjene_grane):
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
            if (dest not in visited
                    and dest not in zabranjeni_cvorovi
                    and (node, dest) not in zabranjene_grane):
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


def broj_disjunktnih_puteva(graph, start, end):
    zabranjeni_cvorovi = frozenset()
    zabranjene_grane = frozenset()
    broj = 0
    path = breadth_first_search(graph, start, end, zabranjeni_cvorovi, zabranjene_grane)
    while path:
        broj += 1
        zabranjeni_cvorovi = zabranjeni_cvorovi | frozenset(path[1:-1])
        zabranjene_grane = zabranjene_grane | frozenset(pairwise(path))
        path = breadth_first_search(graph, start, end, zabranjeni_cvorovi, zabranjene_grane)
    return broj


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
    print(broj_disjunktnih_puteva(graf, "A", "J"))
    # očekivano: 2   (A C F J, pa A B E G J)

    # Usmeren graf sa direktnom granom S -> T.
    usmeren = {
        "S": ["A", "B", "T"],
        "A": ["T"],
        "B": ["A"],
        "T": [],
    }
    print(broj_disjunktnih_puteva(usmeren, "S", "T"))
    # očekivano: 2   (S T, pa S A T; S B A T deli čvor A)
