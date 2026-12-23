"""Lab vežba 4 – Zadatak 7: tabla 3×3 sa zbirom 15

Na tablu 3×3 treba rasporediti brojeve od 1 do 9, tako da zbir svake vrste i
svake kolone bude 15. Na početku je 1 u gornjem levom uglu, a 3 u donjem
desnom. Igrač u svakom koraku upisuje jednu cifru u jedno polje. Rezultat je
niz tabli od početne do popunjene.

Stanje: tuple od 9 brojeva (tabla red po red), 0 je prazno polje.
Operator (nova_stanja): u prvo prazno polje (red po red) upisuje se cifra
koja još nije na tabli. Novo stanje mora biti validno (validno): zbir
popunjene vrste ili kolone je 15, a zbir nepopunjene je manji od 15.
Redosled popunjavanja ne menja konačnu tablu. Zato se uvek popunjava prvo
prazno polje, da se ista tabla ne bi dobijala na više načina.
Cilj (cilj): tabla je popunjena i validna.
Heuristika (h_function): zbir onoga što nepopunjenim vrstama i kolonama
fali do 15. Prednost imaju table čije su linije bliže zbiru 15, pa za
preostala polja ostaje malo mogućnosti i pogrešne grane se brzo odsecaju.
Algoritam: best_first_search sa vežbi. U red sa prioritetom ide par
(heuristika, stanje). Ciljno stanje nije unapred poznato, pa se proverava
funkcijom cilj. Ako dva stanja imaju istu heuristiku, bira se manje stanje
(poređenje tuple-ova), pa je redosled uvek isti.
"""

import queue


def validno(stanje):
    vrste = [stanje[i * 3:i * 3 + 3] for i in range(3)]
    kolone = [stanje[i::3] for i in range(3)]
    return all(
        sum(linija) == 15 if 0 not in linija else sum(linija) < 15
        for linija in vrste + kolone
    )


def nova_stanja(stanje):
    if 0 not in stanje:
        return []
    i = stanje.index(0)
    kandidati = (stanje[:i] + (cifra,) + stanje[i + 1:] for cifra in range(1, 10) if cifra not in stanje)
    return [s for s in kandidati if validno(s)]


def cilj(stanje):
    return 0 not in stanje and validno(stanje)


def h_function(stanje):
    vrste = [stanje[i * 3:i * 3 + 3] for i in range(3)]
    kolone = [stanje[i::3] for i in range(3)]
    return sum(15 - sum(linija) for linija in vrste + kolone if 0 in linija)


def popuni_tablu(start):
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
    put = popuni_tablu((1, 0, 0, 0, 0, 0, 0, 0, 3))
    for korak, stanje in enumerate(put):
        print("korak", korak)
        print(stanje[0], stanje[1], stanje[2])
        print(stanje[3], stanje[4], stanje[5])
        print(stanje[6], stanje[7], stanje[8])
    # očekivano: 7 upisa (9, 5, 6, 2, 7, 8, 4); poslednja tabla je ista kao u PDF-u
    # korak 7
    # 1 9 5
    # 6 2 7
    # 8 4 3
