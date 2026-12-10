"""Računske vežbe CSP – Primer 2: bojenje grafa, forward checking

Isti graf i boje kao u primeru 1. Čvorovi se boje redom 1, 2, 5, 4, 3, kao
„Order” na slajdu (CSP str. 15–20).

Backtracking sa forward checking-om:
- stanje je par (dodela, domeni), kao u primeru 1;
- suzi_domene je forward checking: posle bojenja čvora ta boja se briše iz
  domena njegovih neobojenih suseda;
- nova_stanja uzima prvi neobojen čvor i pravi stanje za svaku boju iz
  njegovog domena. Ako je neki domen prazan (ima_prazan_domen), stanje nema
  sledbenike: to je „FC: failure” i pretraga se vraća na poslednji izbor;
- cilj je stanje u kom su svi čvorovi obojeni.

Slajd nema Python kod. Ovo je depth_first_search sa vežbi (AT1) za prostor
stanja, kao u lab 5. Razlike u odnosu na lab 5:
- funkcija vraća korake (stanja redom kojim ih pretraga obrađuje), a ne put,
  jer slajd prikazuje svaki korak;
- stanje sa praznim domenom se pravi, da bi se neuspeli korak video kao red
  sa „FC: failure”, kao na slajdu.

Napomena: slajd za čvor 5 prvo bira B (str. 17). Tada domen čvora 3 ostaje
prazan (FC: failure) i pretraga se vraća na 5 = R (str. 18). Kod probava boje
redom R, G, B, pa odmah bira 5 = R i nema vraćanja. Kraj je isti kao na
slajdu (str. 20): 1 = R, 2 = G, 5 = R, 4 = G, 3 = B.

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


def nova_stanja(stanje, graph):
    dodela, domeni = stanje
    if ima_prazan_domen(domeni):
        return list()
    cvor = domeni[0][0]
    rezultat = list()
    for boja in domeni[0][1]:
        rezultat.append((dodela + ((cvor, boja),), suzi_domene(domeni, cvor, boja, graph)))
    return rezultat


def cilj(stanje):
    return len(stanje[1]) == 0


def bojenje_grafa_forward_checking(graph, boje=("R", "G", "B")):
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
    koraci = bojenje_grafa_forward_checking(graf)
    print(tabela_u_tekst(koraci, list(graf), ("R", "G", "B")))
    # očekivano (CSP str. 20, bez reda 5 = B sa „FC: failure”):
    # 1         2         5         4         3
    # {R,G,B}   {R,G,B}   {R,G,B}   {R,G,B}   {R,G,B}
    # R         {-,G,B}   {R,G,B}   {R,G,B}   {-,G,B}
    # R         G         {R,-,B}   {R,G,B}   {-,-,B}
    # R         G         R         {-,G,B}   {-,-,B}
    # R         G         R         G         {-,-,B}
    # R         G         R         G         B
