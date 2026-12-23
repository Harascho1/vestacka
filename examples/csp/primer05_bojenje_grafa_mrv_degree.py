"""Računske vežbe CSP – Primer 5: bojenje grafa, forward checking, MRV i Degree

Isti graf i boje kao u primeru 1 (CSP str. 31–35). Sledeći čvor bira MRV
heuristika (najmanje preostalih boja), a kad više čvorova ima isto, među njima
bira Degree (najviše neobojenih suseda). Ako su i stepeni isti, bira se prvi
po redu u grafu (1, 2, 5, 4, 3). Na početku svi domeni imaju 3 boje, pa prvi
čvor bira Degree: „Start: 3 (Degree Heuristics)”.

Backtracking sa forward checking-om, kao u primeru 2. Jedina razlika je
nova_stanja: čvor ne uzima redom, nego ga bira izbor_promenljive.

Slajd nema Python kod. Kod je isti kao u primeru 2, a izbor_promenljive prvo
nađe čvorove sa najmanjim domenom (MRV), pa među njima uzme onaj sa najvećim
stepenom (Degree), kao u primeru 3.

Napomena: rezultat je kao na slajdu: prvo 3, pa 2, 5, i boje 3 = R, 2 = G,
5 = B, 4 = G, 1 = B. Slajd na kraju boji 4 pa 1 (str. 34–35), a kod 1 pa 4:
tada oba čvora imaju po jednu boju i 0 neobojenih suseda, pa je izbor
izjednačen i kod uzima prvi po redu u grafu. Boje su iste. Kolone tabele su
redom 3, 2, 5, 4, 1, kao na slajdu.

Pravila: knowledge/pravila/pretraga/csp.md
"""

import queue


def suzi_domene(domeni, cvor, boja, graph):
    novi_domeni = list()
    for drugi, domen in domeni:
        if drugi != cvor:
            if drugi in graph[cvor]:
                novi_domeni.append((drugi, tuple(b for b in domen if b != boja)))
            else:
                novi_domeni.append((drugi, domen))
    return tuple(novi_domeni)


def ima_prazan_domen(domeni):
    for _, domen in domeni:
        if len(domen) == 0:
            return True
    return False


def stepen(cvor, domeni, graph):
    broj = 0
    for drugi, _ in domeni:
        if drugi in graph[cvor]:
            broj = broj + 1
    return broj


def izbor_promenljive(domeni, graph):
    najmanje = min(len(domen) for _, domen in domeni)
    kandidati = [x for x in domeni if len(x[1]) == najmanje]
    return max(kandidati, key=lambda x: stepen(x[0], domeni, graph))[0]


def nova_stanja(stanje, graph):
    dodela, domeni = stanje
    if ima_prazan_domen(domeni):
        return list()
    cvor = izbor_promenljive(domeni, graph)
    rezultat = list()
    for boja in dict(domeni)[cvor]:
        rezultat.append((dodela + ((cvor, boja),), suzi_domene(domeni, cvor, boja, graph)))
    return rezultat


def cilj(stanje):
    return len(stanje[1]) == 0


def bojenje_grafa_mrv_degree(graph, boje=("R", "G", "B")):
    start = (tuple(), tuple((cvor, boje) for cvor in graph))
    koraci = list()
    if cilj(start):
        koraci.append(start)
        return koraci
    stack_nodes = queue.LifoQueue()
    visited = set()
    visited.add(start)
    stack_nodes.put(start)
    found_dest = False
    while (not found_dest) and (not stack_nodes.empty()):
        node = stack_nodes.get()
        koraci.append(node)
        for dest in reversed(nova_stanja(node, graph)):
            if dest not in visited:
                if cilj(dest):
                    found_dest = True
                    koraci.append(dest)
                    break
                visited.add(dest)
                stack_nodes.put(dest)
    return koraci


def domen_u_tekst(domen, vrednosti):
    delovi = list()
    for vrednost in vrednosti:
        if vrednost in domen:
            delovi.append(vrednost)
        else:
            delovi.append("-")
    return "{" + ",".join(delovi) + "}"


def tabela_u_tekst(koraci, promenljive, vrednosti):
    zaglavlje = ""
    for promenljiva in promenljive:
        zaglavlje = zaglavlje + f"{promenljiva:<10}"
    redovi = list()
    redovi.append(zaglavlje.rstrip())
    for dodela, domeni in koraci:
        dodeljeno = dict(dodela)
        preostalo = dict(domeni)
        red = ""
        for promenljiva in promenljive:
            if promenljiva in dodeljeno:
                polje = dodeljeno[promenljiva]
            else:
                polje = domen_u_tekst(preostalo[promenljiva], vrednosti)
            red = red + f"{polje:<10}"
        if ima_prazan_domen(domeni):
            red = red + "FC: failure"
        redovi.append(red.rstrip())
    return "\n".join(redovi)


if __name__ == "__main__":
    # Graf sa slajdova (CSP str. 2): čvorovi redom 1, 2, 5, 4, 3.
    graf = {
        1: [2, 3],
        2: [1, 3, 5],
        5: [2, 3, 4],
        4: [3, 5],
        3: [1, 2, 4, 5],
    }
    koraci = bojenje_grafa_mrv_degree(graf)
    print("obilazak:", ", ".join(str(cvor) for cvor, _ in koraci[-1][0]))
    print(tabela_u_tekst(koraci, [3, 2, 5, 4, 1], ("R", "G", "B")))
    # očekivano (boje kao na CSP str. 35, slajd boji 4 pre 1):
    # obilazak: 3, 2, 5, 1, 4
    # 3         2         5         4         1
    # {R,G,B}   {R,G,B}   {R,G,B}   {R,G,B}   {R,G,B}
    # R         {-,G,B}   {-,G,B}   {-,G,B}   {-,G,B}
    # R         G         {-,-,B}   {-,G,B}   {-,-,B}
    # R         G         B         {-,G,-}   {-,-,B}
    # R         G         B         {-,G,-}   B
    # R         G         B         G         B
