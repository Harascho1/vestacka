"""Lab vežba 4 – Zadatak 5: grupisanje kuglica po bojama

U nizu je po 4 plavih, zelenih i crvenih kuglica. Igrač u svakom koraku
zamenjuje mesta dvema susednim kuglicama. Niz treba preurediti tako da
kuglice iste boje budu jedna do druge. Rezultat je niz stanja od početnog
do krajnjeg.

Boje se zapisuju slovima: Z zelena, C crvena, P plava.

Stanje: string sa bojama kuglica redom.
Operator (nova_stanja): zamena mesta dve susedne kuglice. Zamena dve
kuglice iste boje ne menja niz, pa se ne pravi.
Cilj (cilj): svaka boja čini jednu celinu. Tada se boja u nizu menja tačno
(broj boja − 1) puta.
Algoritam: breadth_first_search sa vežbi. Svaka zamena je jedan korak, pa
traženje po širini nalazi najmanji broj zamena.
"""

import queue
from itertools import pairwise


def nova_stanja(stanje):
    return [
        stanje[:i] + stanje[i + 1] + stanje[i] + stanje[i + 2:]
        for i in range(len(stanje) - 1)
        if stanje[i] != stanje[i + 1]
    ]


def cilj(stanje):
    return sum(a != b for a, b in pairwise(stanje)) == len(set(stanje)) - 1


def poredjaj_kuglice(start):
    if cilj(start):
        path = list()
        path.append(start)
        return path
    queue_nodes = queue.Queue()
    visited = set()
    prev_nodes = dict()
    prev_nodes[start] = None
    visited.add(start)
    queue_nodes.put(start)
    found_dest = False
    end = None
    while (not found_dest) and (not queue_nodes.empty()):
        node = queue_nodes.get()
        for dest in nova_stanja(node):
            if dest not in visited:
                prev_nodes[dest] = node
                if cilj(dest):
                    found_dest = True
                    end = dest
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
    # Početni niz iz PDF-a.
    put = poredjaj_kuglice("ZCPCZPPCZZPC")
    for korak, stanje in enumerate(put):
        print(f"{korak:2} {stanje}")
    # očekivano: 23 zamene (najmanje moguće)
    #  0 ZCPCZPPCZZPC
    #  1 CZPCZPPCZZPC
    #  2 CZCPZPPCZZPC
    #  ...
    # 22 CCCZCZZZPPPP
    # 23 CCCCZZZZPPPP
