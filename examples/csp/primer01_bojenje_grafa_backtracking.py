"""Računske vežbe CSP – Primer 1: bojenje grafa, backtracking

Čvorove grafa treba obojiti bojama R, G i B tako da nijedna dva susedna čvora
nemaju istu boju (CSP str. 2–4). Čvorovi se boje redom 1, 2, 5, 4, 3, kao
„Obilazak” na slajdu, a boje se probaju redom R, G, B (CSP str. 5–14).

Backtracking bez forward checking-a:
- stanje je par (dodela, domeni): dodela su parovi (čvor, boja) redom bojenja,
  a domeni su parovi (čvor, boje) za neobojene čvorove. Domeni se ne sužavaju,
  jer backtracking ne gleda unapred;
- nova_stanja uzima prvi neobojen čvor i pravi stanje za svaku boju koja se ne
  poklapa sa bojom nekog obojenog suseda (u_skladu). Ako takve boje nema,
  stanje nema sledbenike i pretraga se vraća na poslednji izbor;
- cilj je stanje u kom su svi čvorovi obojeni.

Slajd nema Python kod. Ovo je depth_first_search sa vežbi (AT1) za prostor
stanja, kao u lab 5, samo što funkcija vraća korake (stanja redom kojim ih
pretraga obrađuje), a ne put, jer slajd prikazuje svaki korak.

Napomena: slajd za čvor 5 prvo bira B (str. 7). Tada 3 ne može da se oboji ni
posle 4 = R ni posle 4 = G, pa se pretraga vraća na 5 = R (str. 9–14). Kod
probava boje redom R, G, B, pa odmah bira 5 = R i ne vraća se. Kraj je isti
kao na slajdu: 1 = R, 2 = G, 5 = R, 4 = G, 3 = B.

Pravila: knowledge/pravila/pretraga/csp.md
"""

import queue


def u_skladu(dodela, cvor, boja, graph):
    for drugi, druga_boja in dodela:
        if drugi in graph[cvor] and druga_boja == boja:
            return False
    return True


def nova_stanja(stanje, graph):
    dodela, domeni = stanje
    cvor = domeni[0][0]
    rezultat = list()
    for boja in domeni[0][1]:
        if u_skladu(dodela, cvor, boja, graph):
            rezultat.append((dodela + ((cvor, boja),), domeni[1:]))
    return rezultat


def cilj(stanje):
    return len(stanje[1]) == 0


def bojenje_grafa_backtracking(graph, boje=("R", "G", "B")):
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
        redovi.append(red.rstrip())
    return "\n".join(redovi)


if __name__ == "__main__":
    # Graf sa slajdova (CSP str. 2): čvorovi redom 1, 2, 5, 4, 3, kao „Obilazak”.
    graf = {
        1: [2, 3],
        2: [1, 3, 5],
        5: [2, 3, 4],
        4: [3, 5],
        3: [1, 2, 4, 5],
    }
    koraci = bojenje_grafa_backtracking(graf)
    print(tabela_u_tekst(koraci, list(graf), ("R", "G", "B")))
    # očekivano (kraj kao na CSP str. 14, bez grane 5 = B):
    # 1         2         5         4         3
    # {R,G,B}   {R,G,B}   {R,G,B}   {R,G,B}   {R,G,B}
    # R         {R,G,B}   {R,G,B}   {R,G,B}   {R,G,B}
    # R         G         {R,G,B}   {R,G,B}   {R,G,B}
    # R         G         R         {R,G,B}   {R,G,B}
    # R         G         R         G         {R,G,B}
    # R         G         R         G         B
