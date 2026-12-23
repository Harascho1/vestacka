"""Računske vežbe CSP – Primer 8: 4 kraljice, forward checking i LCV

Isti problem kao u primeru 7 (CSP str. 52–60). Kraljice se postavljaju redom
K1, K2, K3, K4, kao „Obilazak” na slajdu, a LCV heuristika bira redosled
kolona: prvo kolona koja ostalim kraljicama ostavlja najviše slobodnih kolona
(broj_vrednosti), tj. koja ih najmanje ograničava. Kod izjednačenja ostaje
redosled kolona 1, 2, 3, 4.

Backtracking sa forward checking-om, kao u primeru 7. Jedina razlika je
nova_stanja: vrstu uzima redom, a sledbenike vraća sortirane po broju
slobodnih kolona.

Slajd nema Python kod. Kod je kao u primeru 6, a napada i suzi_domene su kao
u primeru 7.

Napomena: tok je kao na slajdovima do povratka na K1: K1 = 1, pa K2 = 4 pre
K2 = 3, K3 = 2 (K4 ostaje bez kolone, FC: failure), pa K2 = 3 (K3 ostaje bez
kolone, FC: failure). Tu se rezultat razlikuje: slajd posle K1 = 1 uzima
K1 = 3 i dobija (K1,K2,K3,K4)=(3,1,4,2), a kod uzima K1 = 2 i dobija
(2,4,1,3). Svaka kolona za K1 ostavlja ostalim kraljicama po 6 slobodnih
kolona, pa ih LCV ne razlikuje i kod zadržava redosled kolona. Slajd ne
navodi pravilo po kom je izabrana 3. Isto je i u lab 5 (zadatak 6).

Pravila: knowledge/pravila/pretraga/csp.md
"""

import queue


def napada(pos, drugi_pos):
    return pos[1] == drugi_pos[1] or abs(pos[0] - drugi_pos[0]) == abs(pos[1] - drugi_pos[1])


def suzi_domene(domeni, vrsta, kolona):
    novi_domeni = list()
    for druga, domen in domeni:
        if druga != vrsta:
            slobodne = tuple(k for k in domen if not napada((vrsta, kolona), (druga, k)))
            novi_domeni.append((druga, slobodne))
    return tuple(novi_domeni)


def ima_prazan_domen(domeni):
    for _, domen in domeni:
        if len(domen) == 0:
            return True
    return False


def broj_vrednosti(domeni):
    broj = 0
    for _, domen in domeni:
        broj = broj + len(domen)
    return broj


def nova_stanja(stanje):
    dodela, domeni = stanje
    if ima_prazan_domen(domeni):
        return list()
    vrsta = domeni[0][0]
    rezultat = list()
    for kolona in domeni[0][1]:
        rezultat.append((dodela + ((vrsta, kolona),), suzi_domene(domeni, vrsta, kolona)))
    return sorted(rezultat, key=lambda x: broj_vrednosti(x[1]), reverse=True)


def cilj(stanje):
    return len(stanje[1]) == 0


def kraljice_lcv(n=4):
    start = (tuple(), tuple((vrsta, tuple(range(1, n + 1))) for vrsta in range(1, n + 1)))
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
        for dest in reversed(nova_stanja(node)):
            if dest not in visited:
                if cilj(dest):
                    found_dest = True
                    koraci.append(dest)
                    break
                visited.add(dest)
                stack_nodes.put(dest)
    return koraci


def domen_u_tekst(domen, n):
    delovi = list()
    for vrednost in range(1, n + 1):
        if vrednost in domen:
            delovi.append(str(vrednost))
        else:
            delovi.append("-")
    return "{" + ",".join(delovi) + "}"


def tabela_u_tekst(koraci, n):
    zaglavlje = ""
    for vrsta in range(1, n + 1):
        zaglavlje = zaglavlje + f"K{vrsta:<11}"
    redovi = list()
    redovi.append(zaglavlje.rstrip())
    for dodela, domeni in koraci:
        kraljice = dict(dodela)
        slobodne = dict(domeni)
        red = ""
        for vrsta in range(1, n + 1):
            if vrsta in kraljice:
                polje = kraljice[vrsta]
            else:
                polje = domen_u_tekst(slobodne[vrsta], n)
            red = red + f"{polje:<12}"
        if ima_prazan_domen(domeni):
            red = red + "FC: failure"
        redovi.append(red.rstrip())
    return "\n".join(redovi)


def resenje_u_tekst(dodela, n):
    kraljice = dict(dodela)
    imena = list()
    kolone = list()
    for vrsta in range(1, n + 1):
        imena.append(f"K{vrsta}")
        kolone.append(str(kraljice[vrsta]))
    return "(" + ",".join(imena) + ")=(" + ",".join(kolone) + ")"


if __name__ == "__main__":
    koraci = kraljice_lcv(4)
    print(tabela_u_tekst(koraci, 4))
    print(resenje_u_tekst(koraci[-1][0], 4))
    # očekivano (do povratka na K1 kao CSP str. 52–57, slajd zatim uzima K1 = 3):
    # K1          K2          K3          K4
    # {1,2,3,4}   {1,2,3,4}   {1,2,3,4}   {1,2,3,4}
    # 1           {-,-,3,4}   {-,2,-,4}   {-,2,3,-}
    # 1           4           {-,2,-,-}   {-,-,3,-}
    # 1           4           2           {-,-,-,-}   FC: failure
    # 1           3           {-,-,-,-}   {-,2,-,-}   FC: failure
    # 2           {-,-,-,4}   {1,-,3,-}   {1,-,3,4}
    # 2           4           {1,-,-,-}   {1,-,3,-}
    # 2           4           1           {-,-,3,-}
    # 2           4           1           3
    # (K1,K2,K3,K4)=(2,4,1,3)
