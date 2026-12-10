"""Lab vežba 5 – Zadatak 6: kraljice na tabli 4×4, forward checking i LCV

Na šahovsku tablu 4×4 treba postaviti 4 kraljice tako da se ne napadaju.
Rezultat je niz stanja od prazne table do table sa svim kraljicama.

CSP, kao na slajdovima (CSP str. 3 i 42): dve kraljice u istoj vrsti bi se
napadale, pa je u svakoj vrsti tačno jedna. Zato su promenljive kraljice
K1..Kn, gde je Ki kraljica u i-toj vrsti, a vrednost je kolona te kraljice.
Domen svake kraljice su kolone 1..n. Ograničenje (napada): dve kraljice nisu u
istoj koloni ni na istoj dijagonali. Vrste i kolone se broje od 1, kao na
slajdovima.

Stanje: par (dodela, domeni). dodela je tuple parova (vrsta, kolona) redom
kojim su kraljice postavljene, a domeni je tuple parova (vrsta, kolone) za
vrste bez kraljice.
Operator (nova_stanja): kraljica se postavlja u prvu vrstu bez kraljice (LCV
ne bira promenljivu, nego redosled vrednosti). Za svaku slobodnu kolonu pravi
se novo stanje, a stanja se uređuju LCV heuristikom: prva je kolona koja
ostalim vrstama ostavlja najviše slobodnih kolona (broj_vrednosti), tj. koja
najmanje ograničava ostale kraljice. Kod izjednačenja ostaje redosled kolona.
Forward checking (suzi_domene): posle postavljanja kraljice iz domena ostalih
vrsta brišu se kolone koje ona napada (ista kolona i obe dijagonale). Stanje u
kom neka vrsta ostane bez slobodne kolone se ne pravi, jer iz njega nema
rešenja.
Cilj (cilj): u svakoj vrsti je kraljica.
Algoritam: depth_first_search (traženje po dubini) sa vežbi, kako traži
napomena vežbe. Sledbenici se stavljaju na stek obrnutim redom, pa se prvo
skida najmanje ograničavajuća kolona. Kad grana nema nastavak, pretraga se
vraća na poslednji izbor (backtracking). Ciljno stanje nije unapred poznato,
pa se proverava funkcijom cilj.

Napomena: tok je kao na slajdovima „CSP FC LCV 4 kraljice” (CSP str. 52–60):
prvo K1 = 1, pa K2 = 4 pre K2 = 3 (K2 = 3 isprazni K3), pa K3 = 2, koja isprazni
K4, pa se pretraga vraća na K1. Tu se rezultat razlikuje: slajd posle K1 = 1
uzima K1 = 3 i dobija (K1,K2,K3,K4)=(3,1,4,2), a kod uzima K1 = 2 i dobija
(2,4,1,3). Svaka kolona za K1 ostavlja ostalim kraljicama po 6 slobodnih
kolona, pa ih LCV ne razlikuje i kod zadržava redosled kolona 1, 2, 3, 4. Slajd
ne navodi pravilo po kom je izabrana 3. Main blok ispisuje domene kao slajdovi:
kolona kraljice ili slobodne kolone, gde je „-” obrisana kolona.
"""

import queue


def napada(pos, drugi_pos):
    return pos[1] == drugi_pos[1] or abs(pos[0] - drugi_pos[0]) == abs(pos[1] - drugi_pos[1])


def suzi_domene(domeni, vrsta, kolona):
    return tuple((druga, tuple(k for k in domen if not napada((vrsta, kolona), (druga, k))))
                 for druga, domen in domeni if druga != vrsta)


def broj_vrednosti(domeni):
    return sum(len(domen) for _, domen in domeni)


def nova_stanja(stanje):
    dodela, domeni = stanje
    vrsta = domeni[0][0]
    rezultat = list()
    for kolona in domeni[0][1]:
        novi_domeni = suzi_domene(domeni, vrsta, kolona)
        if all(len(domen) > 0 for _, domen in novi_domeni):
            rezultat.append((dodela + ((vrsta, kolona),), novi_domeni))
    return sorted(rezultat, key=lambda x: broj_vrednosti(x[1]), reverse=True)


def cilj(stanje):
    return len(stanje[1]) == 0


def kraljice_lcv(n=4):
    start = (tuple(), tuple((vrsta, tuple(range(1, n + 1))) for vrsta in range(1, n + 1)))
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


def tabela_u_tekst(put, n):
    zaglavlje = ""
    for vrsta in range(1, n + 1):
        zaglavlje = zaglavlje + f"K{vrsta:<11}"
    redovi = list()
    redovi.append(zaglavlje.rstrip())
    for dodela, domeni in put:
        kraljice = dict(dodela)
        slobodne = dict(domeni)
        red = ""
        for vrsta in range(1, n + 1):
            if vrsta in kraljice:
                polje = kraljice[vrsta]
            else:
                polje = domen_u_tekst(slobodne[vrsta], n)
            red = red + f"{polje:<12}"
        redovi.append(red.rstrip())
    return "\n".join(redovi)


def resenje_u_tekst(dodela, n):
    kraljice = dict(dodela)
    imena = ",".join(f"K{vrsta}" for vrsta in range(1, n + 1))
    kolone = ",".join(str(kraljice[vrsta]) for vrsta in range(1, n + 1))
    return f"({imena})=({kolone})"


def tabla_u_tekst(dodela, n):
    kraljice = dict(dodela)
    return "\n".join(" ".join("K" if kraljice.get(vrsta) == kolona else "."
                              for kolona in range(1, n + 1))
                     for vrsta in range(1, n + 1))


if __name__ == "__main__":
    put = kraljice_lcv(4)
    print("obilazak:", ", ".join(f"K{vrsta}" for vrsta, _ in put[-1][0]))
    print(tabela_u_tekst(put, 4))
    print(resenje_u_tekst(put[-1][0], 4))
    print(tabla_u_tekst(put[-1][0], 4))
    # očekivano (K1 = 2 umesto K1 = 3, CSP str. 60):
    # obilazak: K1, K2, K3, K4
    # K1          K2          K3          K4
    # {1,2,3,4}   {1,2,3,4}   {1,2,3,4}   {1,2,3,4}
    # 2           {-,-,-,4}   {1,-,3,-}   {1,-,3,4}
    # 2           4           {1,-,-,-}   {1,-,3,-}
    # 2           4           1           {-,-,3,-}
    # 2           4           1           3
    # (K1,K2,K3,K4)=(2,4,1,3)
    # . K . .
    # . . . K
    # K . . .
    # . . K .
