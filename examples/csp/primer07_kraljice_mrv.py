"""Računske vežbe CSP – Primer 7: 4 kraljice, forward checking i MRV

Na tablu 4×4 treba postaviti 4 kraljice tako da se nijedne dve ne napadaju
(CSP str. 41–42). Promenljiva Ki je kraljica u vrsti i, a njen domen su
kolone 1–4. Kraljice se napadaju ako su u istoj koloni ili na istoj
dijagonali. Sledeću kraljicu bira MRV heuristika: vrsta sa najmanje slobodnih
kolona; kod izjednačenja prva po redu (CSP str. 43–51).

Backtracking sa forward checking-om, kao u primeru 2:
- stanje je par (dodela, domeni): dodela su parovi (vrsta, kolona) redom
  postavljanja, a domeni su parovi (vrsta, slobodne kolone) za prazne vrste;
- suzi_domene je forward checking: posle postavljanja kraljice iz domena
  ostalih vrsta brišu se kolone koje ona napada;
- nova_stanja: ako je neki domen prazan, stanje nema sledbenike („FC:
  failure”). Inače MRV bira vrstu, a za svaku slobodnu kolonu pravi se stanje;
- cilj je stanje u kom je u svakoj vrsti kraljica.

Slajd nema Python kod. Kod je kao u primeru 4, a napada i izbor_promenljive
su kao u lab 5 (zadatak 4).

Napomena: tok je isti kao na slajdovima, sa oba neuspeha: K1 = 1, K2 = 3
(K3 ostaje bez kolone, FC: failure), K2 = 4, K3 = 2 (K4 ostaje bez kolone,
FC: failure), pa povratak na K1 = 2, K2 = 4, K3 = 1, K4 = 3, tj.
(K1,K2,K3,K4)=(2,4,1,3). Slajd isprobane kolone označava sa X, a tabela ih ne
prikazuje: neuspeli korak se vidi kao red sa „FC: failure”.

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


def izbor_promenljive(domeni):
    return min(domeni, key=lambda x: len(x[1]))[0]


def nova_stanja(stanje):
    dodela, domeni = stanje
    if ima_prazan_domen(domeni):
        return list()
    vrsta = izbor_promenljive(domeni)
    rezultat = list()
    for kolona in dict(domeni)[vrsta]:
        rezultat.append((dodela + ((vrsta, kolona),), suzi_domene(domeni, vrsta, kolona)))
    return rezultat


def cilj(stanje):
    return len(stanje[1]) == 0


def kraljice_mrv(n=4):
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
    koraci = kraljice_mrv(4)
    print(tabela_u_tekst(koraci, 4))
    print(resenje_u_tekst(koraci[-1][0], 4))
    # očekivano (CSP str. 43–51, svaki red je jedan slajd):
    # K1          K2          K3          K4
    # {1,2,3,4}   {1,2,3,4}   {1,2,3,4}   {1,2,3,4}
    # 1           {-,-,3,4}   {-,2,-,4}   {-,2,3,-}
    # 1           3           {-,-,-,-}   {-,2,-,-}   FC: failure
    # 1           4           {-,2,-,-}   {-,-,3,-}
    # 1           4           2           {-,-,-,-}   FC: failure
    # 2           {-,-,-,4}   {1,-,3,-}   {1,-,3,4}
    # 2           4           {1,-,-,-}   {1,-,3,-}
    # 2           4           1           {-,-,3,-}
    # 2           4           1           3
    # (K1,K2,K3,K4)=(2,4,1,3)
