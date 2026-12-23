"""Lab vežba 4 – Zadatak 10: domine na tabli 4×5

Skup domina do duple trojke ima 10 domina. Tabla 4×5 je popunjena brojevima
od 0 do 3. Igrač u svakom koraku postavlja jednu dominu preko dva susedna
polja čiji brojevi odgovaraju polovinama domine. Sve domine treba postaviti
na tablu. Rezultat je niz stanja od prazne do popunjene table.

Stanje: par (pokriveno, preostale).
- pokriveno: tuple od 20 brojeva (tabla red po red). 0 je nepokriveno
  polje, a k > 0 znači da polje pokriva k-ta postavljena domina.
- preostale: frozenset domina koje još nisu postavljene, zapisanih kao
  (manji, veći).
Operator (nova_stanja): domina se postavlja preko prvog nepokrivenog polja
(red po red) i njegovog desnog ili donjeg suseda. Domina sa brojevima ta dva
polja mora biti među preostalima. Prvo nepokriveno polje mora pokriti neka
domina, a levi i gornji sused su mu već pokriveni. Zato se ovim ne gubi
nijedno rešenje.
Cilj (cilj): nema preostalih domina.
Heuristika (h_function): broj nepokrivenih polja koja više ne može da pokrije
nijedna preostala domina. Polje se još može pokriti ako ima nepokrivenog
suseda (gore, dole, levo, desno) takvog da je domina sa njihovim brojevima
među preostalima. Ako takvo polje postoji, tabla se više ne može popuniti.
Prednost imaju table na kojima se svako nepokriveno polje još može pokriti.
Algoritam: hill_climbing_search (planinarenje) sa vežbi. Sledbenici se
uređuju po heuristici, pa se prvo obrađuju table bez nepokrivljivih polja.
Ciljno stanje nije unapred poznato, pa se proverava funkcijom cilj.
"""

import queue


def sve_domine(najveci):
    return frozenset((a, b) for a in range(najveci + 1) for b in range(a, najveci + 1))


def nova_stanja(stanje, tabla):
    pokriveno, preostale = stanje
    if 0 not in pokriveno:
        return []
    visina, sirina = len(tabla), len(tabla[0])
    prvo = pokriveno.index(0)
    v, k = divmod(prvo, sirina)
    redni_broj = max(pokriveno) + 1
    rezultat = []
    for v2, k2 in ((v, k + 1), (v + 1, k)):
        drugo = v2 * sirina + k2
        if v2 < visina and k2 < sirina and pokriveno[drugo] == 0:
            domina = tuple(sorted((tabla[v][k], tabla[v2][k2])))
            if domina in preostale:
                novo = tuple(
                    redni_broj if i in (prvo, drugo) else p for i, p in enumerate(pokriveno)
                )
                rezultat.append((novo, preostale - {domina}))
    return rezultat


def cilj(stanje):
    return not stanje[1]


def h_function(stanje, tabla):
    pokriveno, preostale = stanje
    sirina = len(tabla[0])
    slobodna = {divmod(i, sirina) for i, p in enumerate(pokriveno) if p == 0}
    return sum(
        1
        for v, k in slobodna
        if not any(
            tuple(sorted((tabla[v][k], tabla[v2][k2]))) in preostale
            for v2, k2 in ((v - 1, k), (v + 1, k), (v, k - 1), (v, k + 1))
            if (v2, k2) in slobodna
        )
    )


def domine_na_tabli(tabla, najveci=3):
    start = (tuple(0 for red in tabla for _ in red), sve_domine(najveci))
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
        destinations = list()
        for dest in nova_stanja(node, tabla):
            element = (h_function(dest, tabla), dest)
            destinations.append(element)
        for dest_heur in sorted(destinations, reverse=True):
            if dest_heur[1] not in visited:
                prev_nodes[dest_heur[1]] = node
                if cilj(dest_heur[1]):
                    found_dest = True
                    end = dest_heur[1]
                    break
                visited.add(dest_heur[1])
                stack_nodes.put(dest_heur[1])
    path = list()
    if found_dest:
        path.append(end)
        prev = prev_nodes[end]
        while prev is not None:
            path.append(prev)
            prev = prev_nodes[prev]
        path.reverse()
    return path


def korak_u_tekst(pre, posle, tabla):
    sirina = len(tabla[0])
    polja = [divmod(i, sirina) for i, (a, b) in enumerate(zip(pre[0], posle[0])) if a != b]
    (v1, k1), (v2, k2) = polja
    return f"domina {tabla[v1][k1]}-{tabla[v2][k2]} na polja ({v1}, {k1}) i ({v2}, {k2})"


def tabla_u_tekst(pokriveno, sirina):
    return "\n".join(
        " ".join(f"{p:2}" for p in pokriveno[i:i + sirina]) for i in range(0, len(pokriveno), sirina)
    )


if __name__ == "__main__":
    # Tabla iz PDF-a.
    tabla = [
        [2, 3, 2, 2, 2],
        [3, 0, 3, 0, 0],
        [3, 0, 3, 1, 1],
        [0, 1, 1, 1, 2],
    ]
    put = domine_na_tabli(tabla)
    for korak, (pre, posle) in enumerate(zip(put, put[1:]), start=1):
        print(f"{korak:2}: {korak_u_tekst(pre, posle, tabla)}")
    print(tabla_u_tekst(put[-1][0], len(tabla[0])))
    # očekivano: 10 postavljanja
    #  1: domina 2-3 na polja (0, 0) i (0, 1)
    #  2: domina 2-2 na polja (0, 2) i (0, 3)
    #  3: domina 2-0 na polja (0, 4) i (1, 4)
    #  4: domina 3-3 na polja (1, 0) i (2, 0)
    #  5: domina 0-0 na polja (1, 1) i (2, 1)
    #  6: domina 3-0 na polja (1, 2) i (1, 3)
    #  7: domina 3-1 na polja (2, 2) i (3, 2)
    #  8: domina 1-1 na polja (2, 3) i (3, 3)
    #  9: domina 1-2 na polja (2, 4) i (3, 4)
    # 10: domina 0-1 na polja (3, 0) i (3, 1)
    #  1  1  2  2  3
    #  4  5  6  6  3
    #  4  5  7  8  9
    # 10 10  7  8  9
    # PDF prikazuje drugo ispravno rešenje: prvih 7 domina je isto, a domine
    # 1-1 i 1-2 u donjem desnom uglu su tamo vodoravne, a ne uspravne.
