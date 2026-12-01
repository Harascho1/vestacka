"""Lab vežba 4 – Zadatak 9: popunjavanje table 5×5 figurama

Data je prazna tabla 5×5 i 5 figura od po 5 polja (zelena, plava,
narandžasta, crvena i žuta). Igrač u svakom koraku postavlja jednu figuru na
tablu. Svih 5 figura treba postaviti tako da popune tablu. Rezultat je niz
tabli od prazne do popunjene.

Figura je lista polja (vrsta, kolona) u obliku sa slike u PDF-u. Može se
okretati za 90°, 180° i 270° (orijentacije), ali se ne prevrće. Rešenje
postoji i bez prevrtanja. Ako je prevrtanje dozvoljeno, u orijentacije se
dodaje i odraz u ogledalu, [(v, -k) for v, k in oblik].

Stanje: string od 25 znakova (tabla red po red). "." je prazno polje, a
slovo je boja figure koja ga pokriva: Z zelena, P plava, N narandžasta,
C crvena, Ž žuta.
Operator (nova_stanja): figura koja još nije na tabli postavlja se u nekoj
orijentaciji tako da pokrije prvo prazno polje (red po red). Sva njena polja
moraju biti na tabli i slobodna. Prvo prazno polje mora pokriti neka figura,
i to njenim prvim poljem, jer su sva polja pre njega zauzeta. Zato se ovim ne
gubi nijedno rešenje, a ista tabla se ne dobija na više načina.
Cilj (cilj): na tabli nema praznih polja.
Algoritam: depth_first_search sa vežbi. Ciljno stanje nije unapred poznato,
pa se proverava funkcijom cilj.
"""

import queue


def orijentacije(polja):
    rezultat = set()
    oblik = polja
    for _ in range(4):
        oblik = [(k, -v) for v, k in oblik]
        min_v = min(v for v, _ in oblik)
        min_k = min(k for _, k in oblik)
        rezultat.add(tuple(sorted((v - min_v, k - min_k) for v, k in oblik)))
    return sorted(rezultat)


def nova_stanja(stanje, figure, n):
    if "." not in stanje:
        return []
    prvo = stanje.index(".")
    v0, k0 = divmod(prvo, n)
    rezultat = []
    for boja, polja in figure.items():
        if boja in stanje:
            continue
        for oblik in orijentacije(polja):
            pv, pk = oblik[0]
            pozicije = [(v0 + v - pv, k0 + k - pk) for v, k in oblik]
            if all(0 <= v < n and 0 <= k < n and stanje[v * n + k] == "." for v, k in pozicije):
                indeksi = {v * n + k for v, k in pozicije}
                rezultat.append("".join(boja if i in indeksi else c for i, c in enumerate(stanje)))
    return rezultat


def cilj(stanje):
    return "." not in stanje


def slagalica(figure, n=5):
    start = "." * (n * n)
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
        for dest in reversed(nova_stanja(node, figure, n)):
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


def tabla_u_tekst(stanje, n=5):
    return "\n".join(" ".join(stanje[v * n:v * n + n]) for v in range(n))


if __name__ == "__main__":
    # Figure sa slike u PDF-u.
    figure = {
        "Z": [(0, 0), (1, 0), (2, 0), (2, 1), (2, 2)],
        "P": [(0, 0), (1, 0), (1, 1), (2, 0), (2, 1)],
        "N": [(0, 0), (0, 1), (1, 0), (2, 0), (2, 1)],
        "C": [(0, 1), (1, 0), (1, 1), (1, 2), (2, 2)],
        "Ž": [(0, 0), (0, 1), (1, 1), (1, 2), (1, 3)],
    }
    put = slagalica(figure)
    for korak, stanje in enumerate(put):
        print(f"korak {korak}:")
        print(tabla_u_tekst(stanje))
    # očekivano: 5 postavljanja; poslednja tabla
    # korak 5:
    # Z Z Z P P
    # Z Ž P P P
    # Z Ž C N N
    # Ž Ž C C N
    # Ž C C N N
