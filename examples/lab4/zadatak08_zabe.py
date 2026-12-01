"""Lab vežba 4 – Zadatak 8: dve žabe na lokvanjima

8 lokvanja je raspoređeno u krug i označeno brojevima od 0 do 7 u smeru
kazaljke na satu. Prva žaba skače za 1 ili 2 lokvanja u smeru kazaljke na
satu. Druga žaba skače samo kad prva treba da skoči na nju: za 3 lokvanja
ako je prva skočila sa susednog lokvanja (skok 1), odnosno za 4 ako je prva
preskočila jedan lokvanj (skok 2). Prva žaba treba da natera drugu da skoči
na ciljni lokvanj. Rezultat je niz položaja obe žabe do tog trenutka.

Stanje: par (prva, druga), lokvanji na kojima su žabe.
Operator (nova_stanja): prva žaba skače za 1 ili 2. Ako doskoči na drugu,
druga skače za (skok prve + 2).
Cilj (cilj): druga žaba je na ciljnom lokvanju.
Algoritam: breadth_first_search sa vežbi, pa je broj skokova prve žabe
najmanji mogući.
"""

import queue


def nova_stanja(stanje, broj_lokvanja):
    prva, druga = stanje
    rezultat = []
    for skok in (1, 2):
        nova_prva = (prva + skok) % broj_lokvanja
        if nova_prva == druga:
            rezultat.append((nova_prva, (druga + skok + 2) % broj_lokvanja))
        else:
            rezultat.append((nova_prva, druga))
    return rezultat


def cilj(stanje, ciljni):
    return stanje[1] == ciljni


def zabe(prva, druga, ciljni, broj_lokvanja=8):
    start = (prva, druga)
    if cilj(start, ciljni):
        path = list()
        path.append(start)
        return path
    queue_nodes = queue.Queue()
    visited = set()
    prev_nodes = dict()
    prev_nodes[start] = None
    visited.add(start)
    queue_nodes.put(start)
    found_dest = False
    end = None
    while (not found_dest) and (not queue_nodes.empty()):
        node = queue_nodes.get()
        for dest in nova_stanja(node, broj_lokvanja):
            if dest not in visited:
                prev_nodes[dest] = node
                if cilj(dest, ciljni):
                    found_dest = True
                    end = dest
                    break
                visited.add(dest)
                queue_nodes.put(dest)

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
    # Slika iz PDF-a, lokvanji od gornjeg (0) u smeru kazaljke na satu:
    # prva žaba je na 2 (desno), druga na 5 (dole levo), cilj je 6 (levo).
    for korak, (prva, druga) in enumerate(zabe(2, 5, 6)):
        print(f"{korak}: prva {prva}, druga {druga}")
    # očekivano (6 skokova prve žabe, druga skače 5 -> 0 -> 3 -> 6):
    # 0: prva 2, druga 5
    # 1: prva 4, druga 5
    # 2: prva 5, druga 0
    # 3: prva 7, druga 0
    # 4: prva 0, druga 3
    # 5: prva 2, druga 3
    # 6: prva 3, druga 6
