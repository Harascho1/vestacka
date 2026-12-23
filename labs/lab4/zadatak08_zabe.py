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
Heuristika (h_function): druga žaba ide samo u smeru kazaljke na satu, pa do
cilja ima još d lokvanja, d = (ciljni − druga) mod 8. Jedan njen skok je
najviše 4 lokvanja, pa mora da skoči bar ⌈d / 4⌉ puta. Svaki njen skok
izaziva jedan skok prve žabe. Zato je ⌈d / 4⌉ najmanji mogući broj preostalih
skokova prve žabe i heuristika ne precenjuje.
Algoritam: a_star sa vežbi (verzija nad stanjima), svaki skok prve žabe
košta 1. Heuristika ne precenjuje, pa je broj skokova prve žabe najmanji
mogući.
"""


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


def h_function(stanje, ciljni, broj_lokvanja):
    preostalo = (ciljni - stanje[1]) % broj_lokvanja
    return (preostalo + 3) // 4


def zabe(prva, druga, ciljni, broj_lokvanja=8):
    start = (prva, druga)
    found_end = False
    open_set = set()
    open_set.add(start)
    closed_set = set()
    g = {}
    prev_nodes = {}
    g[start] = 0
    prev_nodes[start] = None
    while len(open_set) > 0 and (not found_end):
        node = None
        for next_node in open_set:
            if node is None or ((g[next_node] + h_function(next_node, ciljni, broj_lokvanja), next_node)
                                < (g[node] + h_function(node, ciljni, broj_lokvanja), node)):
                node = next_node
        if cilj(node, ciljni):
            found_end = True
            break
        for destination in nova_stanja(node, broj_lokvanja):
            if destination not in open_set and destination not in closed_set:
                open_set.add(destination)
                prev_nodes[destination] = node
                g[destination] = g[node] + 1
            else:
                if g[destination] > g[node] + 1:
                    g[destination] = g[node] + 1
                    prev_nodes[destination] = node
                    if destination in closed_set:
                        closed_set.remove(destination)
                        open_set.add(destination)
        open_set.remove(node)
        closed_set.add(node)
    path = []
    if found_end:
        while prev_nodes[node] is not None:
            path.append(node)
            node = prev_nodes[node]
        path.append(start)
        path.reverse()
    return path


if __name__ == "__main__":
    # Slika iz PDF-a, lokvanji od gornjeg (0) u smeru kazaljke na satu:
    # prva žaba je na 2 (desno), druga na 5 (dole levo), cilj je 6 (levo).
    for korak, (prva, druga) in enumerate(zabe(2, 5, 6)):
        print(f"{korak}: prva {prva}, druga {druga}")
    # očekivano (6 skokova prve žabe, najmanje moguće; druga skače 5 -> 0 -> 3 -> 6):
    # 0: prva 2, druga 5
    # 1: prva 4, druga 5
    # 2: prva 5, druga 0
    # 3: prva 7, druga 0
    # 4: prva 0, druga 3
    # 5: prva 2, druga 3
    # 6: prva 3, druga 6
