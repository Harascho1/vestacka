"""Lab vežba 4 – Zadatak 4: domine u zatvoren niz

Skup domina do duple četvorke ima 15 domina. Igrač u svakom koraku stavlja
jednu dominu na jedan od krajeva niza, po pravilima domina. Sve domine treba
poređati u niz, tako da se i dve domine na krajevima uklapaju (niz se
zatvara u krug). Rezultat je niz stanja od praznog do završenog niza.

Stanje: par (niz, preostale).
- niz: tuple okrenutih domina (a, b). Desna polovina svake domine je jednaka
  levoj polovini sledeće.
- preostale: frozenset domina koje još nisu postavljene, zapisanih kao
  (manji, veći).
Operator (nova_stanja): prva domina može biti bilo koja. Posle toga se
preostala domina stavlja na desni kraj (okrenuta tako da joj leva polovina
bude jednaka desnom kraju) ili na levi kraj (okrenuta tako da joj desna
polovina bude jednaka levom kraju).
Cilj (cilj): nema preostalih domina, a levi kraj niza je jednak desnom.
Algoritam: depth_first_search sa vežbi. Ciljno stanje nije unapred poznato,
pa se proverava funkcijom cilj.
"""

import queue


def sve_domine(najveci):
    return frozenset((a, b) for a in range(najveci + 1) for b in range(a, najveci + 1))


def nova_stanja(stanje):
    niz, preostale = stanje
    if not niz:
        return [((domina,), preostale - {domina}) for domina in sorted(preostale)]
    levo = niz[0][0]
    desno = niz[-1][1]
    rezultat = []
    for domina in sorted(preostale):
        a, b = domina
        ostale = preostale - {domina}
        if a == desno:
            rezultat.append((niz + ((a, b),), ostale))
        elif b == desno:
            rezultat.append((niz + ((b, a),), ostale))
        if b == levo:
            rezultat.append((((a, b),) + niz, ostale))
        elif a == levo:
            rezultat.append((((b, a),) + niz, ostale))
    return rezultat


def cilj(stanje):
    niz, preostale = stanje
    return not preostale and len(niz) > 0 and niz[0][0] == niz[-1][1]


def domine_u_krug(najveci=4):
    start = ((), sve_domine(najveci))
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


def niz_u_tekst(niz):
    return "".join(f"[{a}|{b}]" for a, b in niz)


if __name__ == "__main__":
    put = domine_u_krug(4)
    for korak, (niz, preostale) in enumerate(put):
        print(f"{korak:2} {niz_u_tekst(niz)}")
    # očekivano: 15 koraka; poslednji niz sadrži svih 15 domina, a levi kraj
    # (4) je jednak desnom (4):
    #  0
    #  1 [0|0]
    #  2 [0|0][0|1]
    #  3 [2|0][0|0][0|1]
    #  ...
    # 14 [4|2][2|0][0|0][0|1][1|1][1|2][2|2][2|3][3|0][0|4][4|1][1|3][3|3][3|4]
    # 15 [4|4][4|2][2|0][0|0][0|1][1|1][1|2][2|2][2|3][3|0][0|4][4|1][1|3][3|3][3|4]
