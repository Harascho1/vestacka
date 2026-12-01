"""Lab vežba 4 – Zadatak 2: pioni na šahovskoj tabli

Na tabli 8×8 je 8 piona, po jedan u svakom redu. Pion se pomera samo levo
ili desno za jedno polje. Pioni treba da se rasporede tako da u svakoj
koloni bude po jedan. Rezultat je niz rasporeda od početnog do krajnjeg.

Stanje: tuple od 8 brojeva. i-ti broj je kolona (0–7) piona u i-tom redu.
Operator (nova_stanja): jedan pion se pomera za jedno polje levo ili desno,
ako ne izlazi sa table. U redu je samo jedan pion, pa ne može da stane na
zauzeto polje.
Cilj (cilj): sve kolone su različite.
Algoritam: a_star sa vežbi, svako pomeranje košta 1. Heuristika: iz kolone
sa k piona bar k − 1 piona viška mora da se prenese u prazne kolone. Svaki
takav prenos je dug bar koliko i rastojanje do najbliže prazne kolone. Zbir
tih rastojanja zato ne precenjuje broj pomeranja, pa A* nalazi najmanji broj
pomeranja.

Izmena u odnosu na a_star sa vežbi: skup za obradu je red sa prioritetom
(queue.PriorityQueue, kao kod best_first_search) uređen po f = g + h.
Stanja ima mnogo (8^8), pa bi traženje minimuma prolaskom kroz ceo skup bilo
presporo. Čvor koji je već obrađen preskače se kad se ponovo izvadi iz reda.
Ako se do obrađenog čvora nađe kraći put, on se vraća na obradu, isto kao u
a_star sa vežbi. Kad dva stanja imaju isto f, red bira manje stanje
(poređenje tuple-ova), pa je rezultat uvek isti.
"""

import queue


def nova_stanja(stanje):
    return [
        stanje[:red] + (stanje[red] + pomeraj,) + stanje[red + 1:]
        for red in range(len(stanje))
        for pomeraj in (-1, 1)
        if 0 <= stanje[red] + pomeraj < len(stanje)
    ]


def cilj(stanje):
    return len(set(stanje)) == len(stanje)


def h_function(stanje):
    prazne = [kolona for kolona in range(len(stanje)) if kolona not in stanje]
    return sum(
        (stanje.count(kolona) - 1) * min(abs(kolona - p) for p in prazne)
        for kolona in set(stanje)
        if stanje.count(kolona) > 1
    )


def pioni(start):
    found_end = False
    priority_queue = queue.PriorityQueue()
    priority_queue.put((h_function(start), start))
    closed_set = set()
    g = {}
    prev_nodes = {}
    g[start] = 0
    prev_nodes[start] = None
    while (not found_end) and (not priority_queue.empty()):
        _, node = priority_queue.get()
        if node in closed_set:
            continue
        if cilj(node):
            found_end = True
            break
        closed_set.add(node)
        for dest in nova_stanja(node):
            if dest not in g or g[node] + 1 < g[dest]:
                g[dest] = g[node] + 1
                prev_nodes[dest] = node
                if dest in closed_set:
                    closed_set.remove(dest)
                priority_queue.put((g[dest] + h_function(dest), dest))

    path = []
    if found_end:
        while prev_nodes[node] is not None:
            path.append(node)
            node = prev_nodes[node]
        path.append(start)
        path.reverse()
    return path


def tabla_u_tekst(stanje):
    return "\n".join(
        " ".join("P" if kolona == pion else "." for kolona in range(len(stanje)))
        for pion in stanje
    )


if __name__ == "__main__":
    # Početna tabla iz PDF-a, redovi odozgo nadole.
    put = pioni((3, 2, 3, 3, 7, 6, 2, 1))
    for korak, stanje in enumerate(put):
        print(korak, stanje)
    print(tabla_u_tekst(put[-1]))
    # očekivano (5 pomeranja, najmanje moguće):
    # 0 (3, 2, 3, 3, 7, 6, 2, 1)
    # 1 (3, 1, 3, 3, 7, 6, 2, 1)
    # 2 (3, 0, 3, 3, 7, 6, 2, 1)
    # 3 (3, 0, 3, 4, 7, 6, 2, 1)
    # 4 (3, 0, 3, 5, 7, 6, 2, 1)
    # 5 (3, 0, 4, 5, 7, 6, 2, 1)
    # . . . P . . . .
    # P . . . . . . .
    # . . . . P . . .
    # . . . . . P . .
    # . . . . . . . P
    # . . . . . . P .
    # . . P . . . . .
    # . P . . . . . .
    # PDF prikazuje drugi ispravan raspored (3, 2, 0, 1, 7, 6, 4, 5), do
    # koga se stiže sa 11 pomeranja.
