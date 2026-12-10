"""Lab vežba 5 – Zadatak 3: bojenje grafa, forward checking i LCV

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
Operator (nova_stanja): boji se prvi neobojen čvor po redu u grafu (LCV ne
bira promenljivu, nego redosled vrednosti). Za svaku boju iz njegovog domena
pravi se novo stanje, a stanja se uređuju LCV heuristikom: prva je boja koja
ostalim čvorovima ostavlja najviše boja (broj_vrednosti), tj. koja najmanje
ograničava susede. Kod izjednačenja ostaje redosled iz domena.
Forward checking (suzi_domene): posle bojenja čvora ta boja se briše iz domena
njegovih neobojenih suseda. Stanje u kom neki domen ostane prazan se ne pravi,
jer iz njega nema rešenja.
Cilj (cilj): svi čvorovi su obojeni.
Algoritam: depth_first_search (traženje po dubini) sa vežbi, kako traži
napomena vežbe. Sledbenici se stavljaju na stek obrnutim redom, pa se prvo
skida najmanje ograničavajuća boja. Kad grana nema nastavak, pretraga se vraća
na poslednji izbor (backtracking). Ciljno stanje nije unapred poznato, pa se
proverava funkcijom cilj.

Napomena: primer je graf sa slajdova (CSP str. 2, PZO str. 39), a rezultat je
isti kao na slajdovima „Forward checking & LCV” (CSP str. 36–40): redosled
1, 2, 5, 4, 3 i boje 1 = R, 2 = G, 5 = R, 4 = G, 3 = B. Za čvor 5 LCV bira R:
R briše jednu boju iz domena čvora 4, a B briše i jedinu boju čvora 3. Main
blok ispisuje tabelu kao na slajdu, uz početno stanje u prvom redu: dodeljena
boja ili domen, gde je „-” obrisana boja.
"""

import queue


def suzi_domene(domeni, cvor, boja, graph):
    return tuple((drugi, tuple(b for b in domen if b != boja) if drugi in graph[cvor] else domen)
                 for drugi, domen in domeni if drugi != cvor)


def broj_vrednosti(domeni):
    return sum(len(domen) for _, domen in domeni)


def nova_stanja(stanje, graph):
    dodela, domeni = stanje
    cvor = domeni[0][0]
    rezultat = list()
    for boja in domeni[0][1]:
        novi_domeni = suzi_domene(domeni, cvor, boja, graph)
        if all(len(domen) > 0 for _, domen in novi_domeni):
            rezultat.append((dodela + ((cvor, boja),), novi_domeni))
    return sorted(rezultat, key=lambda x: broj_vrednosti(x[1]), reverse=True)


def cilj(stanje):
    return len(stanje[1]) == 0


def bojenje_grafa_lcv(graph, boje=("R", "G", "B")):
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
    put = bojenje_grafa_lcv(graf)
    print("obilazak:", ", ".join(str(cvor) for cvor, _ in put[-1][0]))
    print(tabela_u_tekst(put, list(graf), ("R", "G", "B")))
    # očekivano (CSP str. 40):
    # obilazak: 1, 2, 5, 4, 3
    # 1         2         5         4         3
    # {R,G,B}   {R,G,B}   {R,G,B}   {R,G,B}   {R,G,B}
    # R         {-,G,B}   {R,G,B}   {R,G,B}   {-,G,B}
    # R         G         {R,-,B}   {R,G,B}   {-,-,B}
    # R         G         R         {-,G,B}   {-,-,B}
    # R         G         R         G         {-,-,B}
    # R         G         R         G         B
