"""Lab vežba 5 – Zadatak 5: kraljice na tabli 4×4, forward checking i Degree

Na šahovsku tablu 4×4 treba postaviti 4 kraljice tako da se ne napadaju.
Rezultat je niz stanja od prazne table do table sa svim kraljicama.

CSP: dve kraljice u istoj vrsti bi se napadale, pa je u svakoj vrsti tačno
jedna. Zato je promenljiva vrsta, a vrednost kolona kraljice u toj vrsti.
Domen svake vrste su kolone 0..n-1. Ograničenje (napada): dve kraljice nisu u
istoj koloni ni na istoj dijagonali.

Stanje: par (dodela, domeni). dodela je tuple parova (vrsta, kolona) redom
kojim su kraljice postavljene, a domeni je tuple parova (vrsta, kolone) za
vrste bez kraljice.
Operator (nova_stanja): Degree heuristikom (izbor_promenljive) bira vrstu bez
kraljice koja ima ograničenje sa najviše vrsta bez kraljice (stepen); kod
izjednačenja prvu po redu. Za svaku slobodnu kolonu pravi se novo stanje.
Forward checking (suzi_domene): posle postavljanja kraljice iz domena ostalih
vrsta brišu se kolone koje ona napada (ista kolona i obe dijagonale). Stanje u
kom neka vrsta ostane bez slobodne kolone se ne pravi, jer iz njega nema
rešenja.
Cilj (cilj): u svakoj vrsti je kraljica.
Algoritam: depth_first_search (traženje po dubini) sa vežbi, kako traži
napomena vežbe. Na steku su stanja sa neisprobanim kolonama, pa kad grana
nema nastavak, pretraga se vraća na poslednji izbor (backtracking). Ciljno
stanje nije unapred poznato, pa se proverava funkcijom cilj.

Napomena: kraljica u bilo kojoj vrsti može da napadne kraljicu u svakoj drugoj
vrsti (kolona ili dijagonala), pa je graf ograničenja potpun. Zato sve vrste
bez kraljice imaju isti stepen (broj ostalih vrsta bez kraljice) i Degree
heuristika uvek bira prvu po redu. Ovo je osobina problema, a ne greška:
Degree razlikuje promenljive tek kad graf ograničenja nije potpun, kao kod
bojenja grafa (zadatak 2) ili magičnog kvadrata (zadatak 9).
"""

import queue


def napada(pos, drugi_pos):
    return pos[1] == drugi_pos[1] or abs(pos[0] - drugi_pos[0]) == abs(pos[1] - drugi_pos[1])


def suzi_domene(domeni, vrsta, kolona):
    return tuple((druga, tuple(k for k in domen if not napada((vrsta, kolona), (druga, k))))
                 for druga, domen in domeni if druga != vrsta)


def stepen(vrsta, domeni):
    return sum(1 for druga, _ in domeni if druga != vrsta)


def izbor_promenljive(domeni):
    return max(domeni, key=lambda x: stepen(x[0], domeni))[0]


def nova_stanja(stanje):
    dodela, domeni = stanje
    vrsta = izbor_promenljive(domeni)
    rezultat = list()
    for kolona in dict(domeni)[vrsta]:
        novi_domeni = suzi_domene(domeni, vrsta, kolona)
        if all(len(domen) > 0 for _, domen in novi_domeni):
            rezultat.append((dodela + ((vrsta, kolona),), novi_domeni))
    return rezultat


def cilj(stanje):
    return len(stanje[1]) == 0


def kraljice_degree(n=4):
    start = (tuple(), tuple((vrsta, tuple(range(n))) for vrsta in range(n)))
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


def tabla_u_tekst(dodela, n):
    kraljice = dict(dodela)
    return "\n".join(" ".join("K" if kraljice.get(v) == k else "." for k in range(n))
                     for v in range(n))


if __name__ == "__main__":
    put = kraljice_degree(4)
    for dodela, domeni in put[1:]:
        ostali = ", ".join(f"vrsta {vrsta}: {list(domen)}" for vrsta, domen in domeni)
        print(f"kraljica na ({dodela[-1][0]}, {dodela[-1][1]}) | slobodne kolone: {ostali or '-'}")
    print(tabla_u_tekst(put[-1][0], 4))
