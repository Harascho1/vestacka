"""Lab vežba 4 – Zadatak 6: najkraći put na tabli N×N

Na tabli N×N su zabranjena polja, startno i ciljno polje. Figura se pomera
samo na susedno polje, horizontalno ili vertikalno. Traži se najkraći put od
starta do cilja.

Tabla je lista od N listi, kao tabla u primeru sa konjem sa vežbi:
0 za slobodno polje, 1 za zabranjeno.

Stanje: polje na kome je figura, tuple (vrsta, kolona).
Operator (nova_stanja): pomeranje gore, dole, levo ili desno, ako je novo
polje na tabli i nije zabranjeno (validno).
Cilj (cilj): figura je na ciljnom polju.
Algoritam: a_star sa vežbi. Svaki korak košta 1. Heuristika je Menhetn
rastojanje do cilja. Ono ne precenjuje broj koraka, pa A* nalazi najkraći
put.

Ako više polja ima istu procenu f, bira se manje polje (poređenje
tuple-ova). Tako rezultat ne zavisi od redosleda elemenata u skupu.
"""


def validno(polje, tabla):
    n = len(tabla)
    return 0 <= polje[0] < n and 0 <= polje[1] < n and tabla[polje[0]][polje[1]] == 0


def nova_stanja(polje, tabla):
    vrsta, kolona = polje
    susedi = [(vrsta - 1, kolona), (vrsta + 1, kolona), (vrsta, kolona - 1), (vrsta, kolona + 1)]
    return [s for s in susedi if validno(s, tabla)]


def cilj(polje, end):
    return polje == end


def h_function(polje, end):
    return abs(polje[0] - end[0]) + abs(polje[1] - end[1])


def najkraci_put(tabla, start, end):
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
            if node is None or ((g[next_node] + h_function(next_node, end), next_node)
                                < (g[node] + h_function(node, end), node)):
                node = next_node
        if cilj(node, end):
            found_end = True
            break
        for dest in nova_stanja(node, tabla):
            if dest not in open_set and dest not in closed_set:
                open_set.add(dest)
                prev_nodes[dest] = node
                g[dest] = g[node] + 1
            else:
                if g[dest] > g[node] + 1:
                    g[dest] = g[node] + 1
                    prev_nodes[dest] = node
                    if dest in closed_set:
                        closed_set.remove(dest)
                        open_set.add(dest)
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


def tabla_u_tekst(tabla, put):
    return "\n".join(
        " ".join(
            "S" if (v, k) == put[0] else
            "C" if (v, k) == put[-1] else
            "*" if (v, k) in put else
            "#" if tabla[v][k] == 1 else "."
            for k in range(len(tabla))
        )
        for v in range(len(tabla))
    )


if __name__ == "__main__":
    # Tabla 4×4 iz PDF-a: S je na (1, 2), C na (2, 1), zabranjena su (1, 1) i (3, 2).
    tabla = [
        [0, 0, 0, 0],
        [0, 1, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 1, 0],
    ]
    print(najkraci_put(tabla, (1, 2), (2, 1)))
    # očekivano: [(1, 2), (2, 2), (2, 1)]

    # Veća tabla 6×6, gde put mora da obiđe zid.
    tabla = [
        [0, 0, 0, 0, 0, 0],
        [0, 1, 1, 1, 1, 0],
        [0, 0, 0, 0, 1, 0],
        [1, 1, 1, 0, 1, 0],
        [0, 0, 0, 0, 1, 0],
        [0, 1, 1, 1, 1, 0],
    ]
    put = najkraci_put(tabla, (4, 0), (2, 1))
    print(put)
    print(tabla_u_tekst(tabla, put))
    # očekivano: [(4, 0), (4, 1), (4, 2), (4, 3), (3, 3), (2, 3), (2, 2), (2, 1)]
