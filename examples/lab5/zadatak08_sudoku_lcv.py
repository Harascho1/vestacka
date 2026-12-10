"""Lab vežba 5 – Zadatak 8: sudoku 4×4, forward checking i LCV

Matricu 4×4 treba popuniti brojevima od 1 do 4 tako da se isti broj ne nađe
dva puta u istoj vrsti ni u istoj koloni. Neka polja mogu biti unapred
popunjena, a 0 je prazno polje. Rezultat je niz stanja od početne do
popunjene matrice.

CSP: promenljiva je prazno polje pos = (vrsta, kolona), domen su brojevi od 1
do n, a ograničenje je da dva polja u istoj vrsti ili koloni nemaju isti broj.
Tekst zadatka traži samo vrste i kolone, pa kvadrati 2×2 nisu ograničenje.

Stanje: par (dodela, domeni). dodela je tuple parova (pos, broj): prvo zadata
polja, pa popunjena polja redom kojim su popunjavana. domeni je tuple parova
(pos, brojevi) za prazna polja.
Početno stanje (pocetno_stanje): domen praznog polja su brojevi kojih nema u
njegovoj vrsti i koloni.
Operator (nova_stanja): popunjava se prvo prazno polje po redu, vrsta po vrsta
(LCV ne bira promenljivu, nego redosled vrednosti). Za svaki broj iz njegovog
domena pravi se novo stanje, a stanja se uređuju LCV heuristikom: prvi je broj
koji ostalim praznim poljima ostavlja najviše mogućih brojeva
(broj_vrednosti), tj. koji najmanje ograničava ostala polja. Kod izjednačenja
ostaje redosled iz domena.
Forward checking (suzi_domene): upisani broj se briše iz domena praznih polja
u istoj vrsti i koloni. Stanje u kom neko polje ostane bez mogućeg broja se ne
pravi, jer iz njega nema rešenja.
Cilj (cilj): nema praznih polja.
Algoritam: depth_first_search (traženje po dubini) sa vežbi, kako traži
napomena vežbe. Sledbenici se stavljaju na stek obrnutim redom, pa se prvo
skida najmanje ograničavajući broj. Kad grana nema nastavak, pretraga se vraća
na poslednji izbor (backtracking). Ciljno stanje nije unapred poznato, pa se
proverava funkcijom cilj.
"""

import queue


def pocetno_stanje(matrica):
    n = len(matrica)
    dodela = tuple(((v, k), matrica[v][k])
                   for v in range(n) for k in range(n) if matrica[v][k] != 0)
    domeni = tuple(((v, k), tuple(b for b in range(1, n + 1)
                                  if b not in matrica[v]
                                  and b not in [matrica[i][k] for i in range(n)]))
                   for v in range(n) for k in range(n) if matrica[v][k] == 0)
    return (dodela, domeni)


def suzi_domene(domeni, pos, broj):
    return tuple((drugi_pos, tuple(b for b in domen if b != broj)
                  if drugi_pos[0] == pos[0] or drugi_pos[1] == pos[1] else domen)
                 for drugi_pos, domen in domeni if drugi_pos != pos)


def broj_vrednosti(domeni):
    return sum(len(domen) for _, domen in domeni)


def nova_stanja(stanje):
    dodela, domeni = stanje
    pos = domeni[0][0]
    rezultat = list()
    for broj in domeni[0][1]:
        novi_domeni = suzi_domene(domeni, pos, broj)
        if all(len(domen) > 0 for _, domen in novi_domeni):
            rezultat.append((dodela + ((pos, broj),), novi_domeni))
    return sorted(rezultat, key=lambda x: broj_vrednosti(x[1]), reverse=True)


def cilj(stanje):
    return len(stanje[1]) == 0


def sudoku_lcv(matrica):
    start = pocetno_stanje(matrica)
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
        for dest in reversed(nova_stanja(node)):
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


def domen_u_tekst(domen, n):
    delovi = list()
    for vrednost in range(1, n + 1):
        if vrednost in domen:
            delovi.append(str(vrednost))
        else:
            delovi.append("-")
    return "{" + ",".join(delovi) + "}"


def matrica_u_tekst(dodela, n):
    brojevi = dict(dodela)
    return "\n".join(" ".join(str(brojevi.get((v, k), ".")) for k in range(n))
                     for v in range(n))


if __name__ == "__main__":
    matrica = [
        [1, 0, 0, 0],
        [0, 0, 1, 0],
        [0, 3, 0, 0],
        [0, 0, 0, 3],
    ]
    put = sudoku_lcv(matrica)
    print(matrica_u_tekst(put[0][0], 4))
    for pre, posle in zip(put, put[1:]):
        pos, broj = posle[0][-1]
        print(f"polje {pos}: {domen_u_tekst(dict(pre[1])[pos], 4)}, upisan {broj}")
    print(matrica_u_tekst(put[-1][0], 4))
