"""Računske vežbe CSP – Primer 6: bojenje grafa, forward checking i LCV

Isti graf i boje kao u primeru 1 (CSP str. 36–40). Čvorovi se boje redom
1, 2, 5, 4, 3, kao „Order” na slajdu, a LCV heuristika bira redosled boja:
prvo boja koja ostalim čvorovima ostavlja najviše boja (broj_vrednosti), tj.
koja ih najmanje ograničava. Kod izjednačenja ostaje redosled R, G, B.

Backtracking sa forward checking-om, kao u primeru 2. Jedina razlika je
nova_stanja: sledbenike vraća sortirane po broju preostalih boja.

Slajd nema Python kod. Kod je isti kao u primeru 2, uz broj_vrednosti i
sortiranje sledbenika kao u lab 5 (zadatak 3).

Napomena: rezultat je isti kao na slajdu (str. 40): 1 = R, 2 = G, 5 = R,
4 = G, 3 = B, bez vraćanja. Za čvor 5 LCV bira R, jer posle 5 = B domen
čvora 3 ostaje prazan, a posle 5 = R ostaje B.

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


def broj_vrednosti(domeni):
    broj = 0
    for _, domen in domeni:
        broj = broj + len(domen)
    return broj


def nova_stanja(stanje, graph):
    dodela, domeni = stanje
    if ima_prazan_domen(domeni):
        return list()
    cvor = domeni[0][0]
    rezultat = list()
    for boja in domeni[0][1]:
        rezultat.append((dodela + ((cvor, boja),), suzi_domene(domeni, cvor, boja, graph)))
    return sorted(rezultat, key=lambda x: broj_vrednosti(x[1]), reverse=True)


def cilj(stanje):
    return len(stanje[1]) == 0


def bojenje_grafa_lcv(graph, boje=("R", "G", "B")):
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
    # Graf sa slajdova (CSP str. 2): čvorovi redom 1, 2, 5, 4, 3, kao „Order”.
    graf = {
        1: [2, 3],
        2: [1, 3, 5],
        5: [2, 3, 4],
        4: [3, 5],
        3: [1, 2, 4, 5],
    }
    koraci = bojenje_grafa_lcv(graf)
    print(tabela_u_tekst(koraci, list(graf), ("R", "G", "B")))
    # očekivano (CSP str. 40):
    # 1         2         5         4         3
    # {R,G,B}   {R,G,B}   {R,G,B}   {R,G,B}   {R,G,B}
    # R         {-,G,B}   {R,G,B}   {R,G,B}   {-,G,B}
    # R         G         {R,-,B}   {R,G,B}   {-,-,B}
    # R         G         R         {-,G,B}   {-,-,B}
    # R         G         R         G         {-,-,B}
    # R         G         R         G         B
