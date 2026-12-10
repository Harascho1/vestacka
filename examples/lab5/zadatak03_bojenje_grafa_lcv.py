"""Lab vežba 5 – Zadatak 3: bojenje grafa, forward checking i LCV

Čvorove grafa treba obojiti sa tri boje (crvena, zelena i plava) tako da
nijedna dva susedna čvora nemaju istu boju. Rezultat je niz stanja od prazne
dodele do dodele u kojoj je svaki čvor obojen.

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

Napomena: PDF nema primer grafa, pa main blok boji mali graf na kom LCV
menja redosled boja (na mapi Australije iz zadataka 1 i 2 sve boje odbace
isti broj vrednosti, pa se LCV ne vidi).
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


def bojenje_grafa_lcv(graph, boje=("crvena", "zelena", "plava")):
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


if __name__ == "__main__":
    # Za C su crvena, zelena i plava. Plava ostavlja D bez boje, crvena briše
    # crvenu iz domena čvora E, a zelena ne briše ništa, pa LCV bira zelenu.
    # Bez LCV bi C dobio crvenu i pretraga bi morala da se vrati.
    graf = {
        "A": ["B", "D"],
        "B": ["A", "D", "E"],
        "C": ["D", "E"],
        "D": ["A", "B", "C", "E"],
        "E": ["B", "C", "D"],
    }
    put = bojenje_grafa_lcv(graf)
    for dodela, domeni in put[1:]:
        ostali = ", ".join(f"{cvor} {'/'.join(domen)}" for cvor, domen in domeni)
        print(f"{dodela[-1][0]} = {dodela[-1][1]} | domeni: {ostali or '-'}")
    print(dict(put[-1][0]))
