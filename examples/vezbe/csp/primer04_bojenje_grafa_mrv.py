"""Računske vežbe CSP – Primer 4: bojenje grafa, forward checking i MRV

Isti graf i boje kao u primeru 1 (CSP str. 26–30). Sledeći čvor bira MRV
heuristika: neobojen čvor sa najmanje preostalih boja u domenu. Kod
izjednačenja bira se prvi po redu u grafu (1, 2, 5, 4, 3), kao „Start with
order” na slajdu.

Backtracking sa forward checking-om, kao u primeru 2. Jedina razlika je
nova_stanja: čvor ne uzima redom, nego ga bira izbor_promenljive.

Slajd nema Python kod. Kod je isti kao u primeru 2, uz izbor_promenljive kao
u lab 5 (zadatak 1).

Napomena: rezultat je isti kao na slajdu (str. 30): obilazak 1, 2, 3, 5, 4 i
boje 1 = R, 2 = G, 3 = B, 5 = R, 4 = G, bez vraćanja.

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


def izbor_promenljive(domeni):
    return min(domeni, key=lambda x: len(x[1]))[0]


def nova_stanja(stanje, graph):
    dodela, domeni = stanje
    if ima_prazan_domen(domeni):
        return list()
    cvor = izbor_promenljive(domeni)
    rezultat = list()
    for boja in dict(domeni)[cvor]:
        rezultat.append((dodela + ((cvor, boja),), suzi_domene(domeni, cvor, boja, graph)))
    return rezultat


def cilj(stanje):
    return len(stanje[1]) == 0


def bojenje_grafa_mrv(graph, boje=("R", "G", "B")):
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
    # Graf sa slajdova (CSP str. 2): čvorovi redom 1, 2, 5, 4, 3, kao „Start with order”.
    graf = {
        1: [2, 3],
        2: [1, 3, 5],
        5: [2, 3, 4],
        4: [3, 5],
        3: [1, 2, 4, 5],
    }
    koraci = bojenje_grafa_mrv(graf)
    print("obilazak:", ", ".join(str(cvor) for cvor, _ in koraci[-1][0]))
    print(tabela_u_tekst(koraci, list(graf), ("R", "G", "B")))
    # očekivano (CSP str. 30):
    # obilazak: 1, 2, 3, 5, 4
    # 1         2         5         4         3
    # {R,G,B}   {R,G,B}   {R,G,B}   {R,G,B}   {R,G,B}
    # R         {-,G,B}   {R,G,B}   {R,G,B}   {-,G,B}
    # R         G         {R,-,B}   {R,G,B}   {-,-,B}
    # R         G         {R,-,-}   {R,G,-}   B
    # R         G         R         {-,G,-}   B
    # R         G         R         G         B
