"""Lab vežba 5 – Zadatak 9: magični kvadrat 4×4, forward checking i Degree

Matricu 4×4 treba popuniti brojevima od 1 do 16 tako da je zbir u svakoj
vrsti, svakoj koloni, na glavnoj i na sporednoj dijagonali isti. Svaki broj se
koristi tačno jednom, pa je taj zbir n(n² + 1)/2 = 34 (zbir svih brojeva,
136, podeljen na 4 vrste). Rezultat je niz stanja od prazne do popunjene
matrice.

CSP: promenljiva je polje pos = (vrsta, kolona), domen su brojevi od 1 do 16,
a ograničenja su: sva polja imaju različite brojeve i zbir svake linije
(vrste, kolone, dijagonale) je 34.

Stanje: par (dodela, domeni). dodela je tuple parova (pos, broj) redom kojim
su polja popunjavana, a domeni je tuple parova (pos, brojevi) za prazna polja.
Operator (nova_stanja): Degree heuristikom (izbor_promenljive) bira prazno
polje koje je na liniji sa najviše praznih polja (stepen), jer ono najviše
ograničava ostala; kod izjednačenja prvo po redu (vrsta po vrsta). Polje na
dijagonali je na tri linije, a ostala polja na dve, pa polja na dijagonalama
imaju veći stepen. Za svaki broj iz njegovog domena pravi se novo stanje.
Forward checking (suzi_domene): upisani broj se briše iz domena svih praznih
polja, a iz domena praznih polja na istoj liniji brišu se brojevi sa kojima
zbir te linije više ne može da bude 34 (moze_zbir): ostatak do 34 mora moći da
se dobije od preostalih polja linije, gde svako polje nosi od 1 do 16. Kad na
liniji ostane jedno prazno polje, u domenu mu ostaje samo broj koji dopunjuje
zbir do 34. Stanje u kom neko polje ostane bez mogućeg broja se ne pravi, jer
iz njega nema rešenja.
Cilj (cilj): nema praznih polja. Forward checking je svakom polju ostavio samo
brojeve koji poštuju ograničenja, pa je popunjena matrica magični kvadrat.
Algoritam: depth_first_search (traženje po dubini) sa vežbi, kako traži
napomena vežbe. Na steku su stanja sa neisprobanim brojevima, pa kad grana
nema nastavak, pretraga se vraća na poslednji izbor (backtracking). Ciljno
stanje nije unapred poznato, pa se proverava funkcijom cilj.

Napomena: zbog ograničenja da su svi brojevi različiti svako polje je povezano
sa svakim, pa ono svim praznim poljima dodaje isti broj suseda i ne menja
poredak. Zato stepen broji samo prazna polja sa kojima polje deli liniju.
"""

import queue
from functools import cache


@cache
def linije(n):
    vrste = tuple(tuple((v, k) for k in range(n)) for v in range(n))
    kolone = tuple(tuple((v, k) for v in range(n)) for k in range(n))
    dijagonale = (tuple((i, i) for i in range(n)), tuple((i, n - 1 - i) for i in range(n)))
    return vrste + kolone + dijagonale


def moze_zbir(linija, brojevi, pos, broj, n):
    zbir = n * (n * n + 1) // 2
    dodeljeni = [brojevi[p] for p in linija if p in brojevi]
    prazna = len(linija) - len(dodeljeni) - 1
    ostatak = zbir - sum(dodeljeni) - broj
    return prazna <= ostatak <= prazna * n * n


def suzi_domene(dodela, domeni, pos, broj, n):
    brojevi = dict(dodela)
    brojevi[pos] = broj
    return tuple((drugi_pos, tuple(b for b in domen
                                   if b != broj
                                   and all(moze_zbir(linija, brojevi, drugi_pos, b, n)
                                           for linija in linije(n)
                                           if pos in linija and drugi_pos in linija)))
                 for drugi_pos, domen in domeni if drugi_pos != pos)


def stepen(pos, domeni, n):
    prazna = dict(domeni)
    return len({p for linija in linije(n) if pos in linija
                for p in linija if p != pos and p in prazna})


def izbor_promenljive(domeni, n):
    return max(domeni, key=lambda x: stepen(x[0], domeni, n))[0]


def nova_stanja(stanje, n):
    dodela, domeni = stanje
    pos = izbor_promenljive(domeni, n)
    rezultat = list()
    for broj in dict(domeni)[pos]:
        novi_domeni = suzi_domene(dodela, domeni, pos, broj, n)
        if all(len(domen) > 0 for _, domen in novi_domeni):
            rezultat.append((dodela + ((pos, broj),), novi_domeni))
    return rezultat


def cilj(stanje):
    return len(stanje[1]) == 0


def magicni_kvadrat_degree(n=4):
    start = (tuple(), tuple(((v, k), tuple(range(1, n * n + 1)))
                            for v in range(n) for k in range(n)))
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
        for dest in reversed(nova_stanja(node, n)):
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
    for vrednost in range(1, n * n + 1):
        if vrednost in domen:
            delovi.append(str(vrednost))
        else:
            delovi.append("-")
    return "{" + ",".join(delovi) + "}"


def matrica_u_tekst(dodela, n):
    brojevi = dict(dodela)
    return "\n".join(" ".join(f"{brojevi.get((v, k), '.'):>2}" for k in range(n))
                     for v in range(n))


if __name__ == "__main__":
    put = magicni_kvadrat_degree(4)
    for pre, posle in zip(put, put[1:]):
        pos, broj = posle[0][-1]
        print(f"polje {pos}: {domen_u_tekst(dict(pre[1])[pos], 4)}, upisan {broj}")
    print(matrica_u_tekst(put[-1][0], 4))
