def nova_stanja(stanje, boje):
    return [
        stanje[:i] + (boja,) + stanje[i + 1:]
        for i in range(len(stanje))
        for boja in boje
        if boja != stanje[i] and stanje.count(boja) < 4
    ]


def cilj(stanje, end):
    return stanje == end


def h_function(stanje, end):
    return sum(a != b for a, b in zip(stanje, end))


def master_mind(start, end, boje=("bela", "žuta", "crvena", "zelena", "plava")):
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
        for dest in nova_stanja(node, boje):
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


if __name__ == "__main__":
    put = master_mind(("bela", "crvena", "žuta", "plava"), ("plava", "zelena", "bela", "crvena"))
    for korak, stanje in enumerate(put):
        print(korak, stanje)
