"""Lab vežba 4 – Zadatak 3: pogađanje dvanaestocifrenog broja

Igrač pogađa zamišljeni dvanaestocifreni broj. U svakom koraku bira jednu
cifru, a zatim mu se otkrivaju sve pozicije na kojima je ta cifra. Traži se
redosled izbora cifara koji otkriva ceo broj u manje od 10 pokušaja.

Stanje: par (otkriveno, pokusaji).
- otkriveno: string dužine 12, sa otkrivenim ciframa i "_" za neotkrivene
  pozicije,
- pokusaji: string izabranih cifara redom.
Operator (nova_stanja): bira se cifra koja još nije birana, a zatim se
otkrivaju njene pozicije u broju. Posle 9 pokušaja nema novih stanja, jer
rešenje mora imati manje od 10 pokušaja.
Cilj (cilj): nema neotkrivenih pozicija.
Algoritam: hill_climbing_search (planinarenje) sa vežbi. Heuristika stanja
je broj neotkrivenih pozicija. Sledbenici se uređuju po heuristici, pa se
prvo bira cifra koja otkriva najviše pozicija. Cifra koje nema u broju ne
otkriva ništa, pa se bira tek ako ništa bolje ne postoji.

Broj nikad nema svih 10 cifara. Zato je dovoljno izabrati samo cifre koje se
u njemu pojavljuju, a to je najviše 9 pokušaja.
"""

import queue


def otkrij(broj, otkriveno, cifra):
    return "".join(c if c == cifra else o for c, o in zip(broj, otkriveno))


def nova_stanja(stanje, broj):
    otkriveno, pokusaji = stanje
    if len(pokusaji) >= 9:
        return []
    return [
        (otkrij(broj, otkriveno, cifra), pokusaji + cifra)
        for cifra in "0123456789"
        if cifra not in pokusaji
    ]


def cilj(stanje):
    return "_" not in stanje[0]


def h_function(stanje):
    return stanje[0].count("_")


def pogadjanje_broja(broj):
    start = ("_" * len(broj), "")
    if cilj(start):
        path = list()
        path.append(start)
        return path
    stack_nodes = queue.LifoQueue()
    visited = set()
    prev_nodes = dict()
    prev_nodes[start] = None
    visited.add(start)
    stack_nodes.put(start)
    found_dest = False
    end = None
    while (not found_dest) and (not stack_nodes.empty()):
        node = stack_nodes.get()
        destinations = [(h_function(dest), dest) for dest in nova_stanja(node, broj)]
        for dest_heur in sorted(destinations, reverse=True):
            dest = dest_heur[1]
            if dest not in visited:
                prev_nodes[dest] = node
                if cilj(dest):
                    found_dest = True
                    end = dest
                    break
                visited.add(dest)
                stack_nodes.put(dest)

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
    # Broj iz PDF-a.
    put = pogadjanje_broja("271804853428")
    for otkriveno, pokusaji in put:
        print(len(pokusaji), pokusaji[-1:] or "-", otkriveno)
    print("redosled cifara:", put[-1][1], "| broj pokušaja:", len(put[-1][1]))
    # očekivano:
    # 0 - ____________
    # 1 8 ___8__8____8
    # 2 2 2__8__8___28
    # 3 4 2__8_48__428
    # 4 7 27_8_48__428
    # 5 1 2718_48__428
    # 6 0 2718048__428
    # 7 5 27180485_428
    # 8 3 271804853428
    # redosled cifara: 82471053 | broj pokušaja: 8
