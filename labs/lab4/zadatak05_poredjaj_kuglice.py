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
Heuristika (h_function): za svaku boju se broji koliko kuglica druge boje
stoji između njene prve i poslednje kuglice, pa se brojevi saberu. Što je
zbir manji, boje su bolje grupisane. Zbir je 0 tačno u ciljnom stanju.
Algoritam: best_first_search sa vežbi. U red sa prioritetom ide par
(heuristika, stanje). Ciljno stanje nije unapred poznato, pa se proverava
funkcijom cilj. Ako dva stanja imaju istu heuristiku, bira se manji string,
pa je rezultat uvek isti. Zadatak ne traži najmanji broj zamena, pa se ne
koristi a_star: prostor ima 34650 stanja, a a_star sa vežbi bira čvor
prolaskom kroz ceo otvoreni skup, pa bi radio više minuta.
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


def h_function(stanje):
    return sum(stanje.rindex(boja) - stanje.index(boja) + 1 - stanje.count(boja) for boja in set(stanje))


def poredjaj_kuglice(start):
    if cilj(start):
        path = list()
        path.append(start)
        return path
    priority_queue = queue.PriorityQueue()
    visited = set()
    prev_nodes = dict()
    prev_nodes[start] = None
    visited.add(start)
    priority_queue.put((h_function(start), start))
    found_dest = False
    end = None
    while (not found_dest) and (not priority_queue.empty()):
        node = priority_queue.get()
        for dest in nova_stanja(node[1]):
            if dest not in visited:
                prev_nodes[dest] = node[1]
                if cilj(dest):
                    found_dest = True
                    end = dest
                    break
                visited.add(dest)
                priority_queue.put((h_function(dest), dest))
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
        print(f"{korak:2} {stanje} h={h_function(stanje)}")
    # očekivano: 27 zamena
    #  0 ZCPCZPPCZZPC h=18
    #  1 ZCCPZPPCZZPC h=17
    #  2 ZCCZPPPCZZPC h=16
    #  ...
    # 19 CCCCZZPPPPZZ h=4
    #  ...
    # 26 CCCCPPPZPZZZ h=2
    # 27 CCCCPPPPZZZZ h=0
