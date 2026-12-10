"""Lab vežba 5 – Zadatak 2: bojenje grafa, forward checking i Degree

Čvorove grafa treba obojiti sa tri boje (crvena, zelena i plava) tako da
nijedna dva susedna čvora nemaju istu boju. Boje su R (crvena), G (zelena) i
B (plava), kao na slajdovima. Rezultat je niz stanja od prazne dodele do
dodele u kojoj je svaki čvor obojen.

CSP: promenljive su čvorovi, domen svakog čvora su tri boje, a ograničenje je
da susedni čvorovi nemaju istu boju. Graf je u formatu sa vežbi,
{čvor: [susedi]}, i neusmeren je, pa je svaka grana upisana kod oba čvora.

Stanje: par (dodela, domeni). dodela je tuple parova (čvor, boja) redom kojim
su čvorovi obojeni, a domeni je tuple parova (čvor, boje) za čvorove koji još
nisu obojeni.
Operator (nova_stanja): Degree heuristikom (izbor_promenljive) bira neobojen
čvor koji ima najviše neobojenih suseda (stepen), jer on najviše ograničava
ostale; kod izjednačenja prvi po redu u grafu. Za svaku boju iz njegovog
domena pravi se novo stanje.
Forward checking (suzi_domene): posle bojenja čvora ta boja se briše iz domena
njegovih neobojenih suseda. Stanje u kom neki domen ostane prazan se ne pravi,
jer iz njega nema rešenja.
Cilj (cilj): svi čvorovi su obojeni.
Algoritam: depth_first_search (traženje po dubini) sa vežbi, kako traži
napomena vežbe. Na steku su stanja sa neisprobanim bojama, pa kad grana nema
nastavak, pretraga se vraća na poslednji izbor (backtracking). Ciljno stanje
nije unapred poznato, pa se proverava funkcijom cilj.

Napomena: primer je graf sa slajdova (CSP str. 2, PZO str. 39), a rezultat je
kao na slajdovima „Forward checking & Degree Heuristics” (CSP str. 21–25):
prvo 3, jer ima 4 suseda, pa 2, 5, i boje 3 = R, 2 = G, 5 = B, 4 = G, 1 = B.
Slajd na kraju boji 4 pa 1, a kod 1 pa 4: tada oba čvora imaju 0 neobojenih
suseda i samo jednu moguću boju, pa je izbor izjednačen i kod uzima prvi po
redu u grafu (1, 2, 5, 4, 3). Boje su iste. Main blok ispisuje tabelu kao na
slajdovima: dodeljena boja ili domen, gde je „-” obrisana boja.
"""

import queue


def suzi_domene(domeni, cvor, boja, graph):
    return tuple((drugi, tuple(b for b in domen if b != boja) if drugi in graph[cvor] else domen)
                 for drugi, domen in domeni if drugi != cvor)


def stepen(cvor, domeni, graph):
    neobojeni = dict(domeni)
    return sum(1 for sused in graph[cvor] if sused in neobojeni)


def izbor_promenljive(domeni, graph):
    return max(domeni, key=lambda x: stepen(x[0], domeni, graph))[0]


def nova_stanja(stanje, graph):
    dodela, domeni = stanje
    cvor = izbor_promenljive(domeni, graph)
    rezultat = list()
    for boja in dict(domeni)[cvor]:
        novi_domeni = suzi_domene(domeni, cvor, boja, graph)
        if all(len(domen) > 0 for _, domen in novi_domeni):
            rezultat.append((dodela + ((cvor, boja),), novi_domeni))
    return rezultat


def cilj(stanje):
    return len(stanje[1]) == 0


def bojenje_grafa_degree(graph, boje=("R", "G", "B")):
    start = (tuple(), tuple((cvor, boje) for cvor in graph))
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
        for dest in reversed(nova_stanja(node, graph)):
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


def domen_u_tekst(domen, vrednosti):
    delovi = list()
    for vrednost in vrednosti:
        if vrednost in domen:
            delovi.append(vrednost)
        else:
            delovi.append("-")
    return "{" + ",".join(delovi) + "}"


def tabela_u_tekst(put, promenljive, vrednosti):
    zaglavlje = ""
    for promenljiva in promenljive:
        zaglavlje = zaglavlje + f"{promenljiva:<10}"
    redovi = list()
    redovi.append(zaglavlje.rstrip())
    for dodela, domeni in put:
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
    # Graf sa slajdova (CSP str. 2): čvorovi redom 1, 2, 5, 4, 3, kao „Order”.
    graf = {
        1: [2, 3],
        2: [1, 3, 5],
        5: [2, 3, 4],
        4: [3, 5],
        3: [1, 2, 4, 5],
    }
    put = bojenje_grafa_degree(graf)
    print("obilazak:", ", ".join(str(cvor) for cvor, _ in put[-1][0]))
    print(tabela_u_tekst(put, list(graf), ("R", "G", "B")))
    # očekivano (CSP str. 25, isto bojenje):
    # obilazak: 3, 2, 5, 1, 4
    # 1         2         5         4         3
    # {R,G,B}   {R,G,B}   {R,G,B}   {R,G,B}   {R,G,B}
    # {-,G,B}   {-,G,B}   {-,G,B}   {-,G,B}   R
    # {-,-,B}   G         {-,-,B}   {-,G,B}   R
    # {-,-,B}   G         B         {-,G,-}   R
    # B         G         B         {-,G,-}   R
    # B         G         B         G         R
