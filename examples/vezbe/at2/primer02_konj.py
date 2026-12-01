"""Računske vežbe AT2 – Primer 2: problem osvajanja figure konjem

Na šahovskoj tabli je 8 figura koje ne menjaju mesta. Konj sa pozicije (0, 3)
treba da pređe na drugi kraj table (vrsta 7) najkraćim putem, a ne sme da
stane na zauzeto polje (AT2 str. 24).

Rešava se A* nad prostorom stanja (AT2 str. 29–35):
- stanje je pozicija konja, tuple (vrsta, kolona);
- tabla je lista od 8 listi, 1 je figura, a 0 slobodno polje;
- get_destination daje sva polja na koja konj može da skoči, a valid_move
  odbacuje polja van table i zauzeta polja;
- cilj je svako polje u vrsti 7 (`node[0] == 7`), pa se put gradi od `node`;
- svaki skok košta 3, a h_function je 7 - vrsta. Skok pomera konja najviše
  dve vrste, pa heuristika ne precenjuje cenu do cilja.

Rešenje na slajdu (str. 36) je samo slika, a figure na njoj nisu raspoređene
kao u listi `tabla` sa str. 35, pa se put sa slike ne poklapa sa ovim. Put
ispod ima 4 skoka, a manje ne može, jer konj prelazi najviše dve vrste po skoku.
Pozicije su tuple brojeva, pa je redosled skupa uvek isti i rezultat se ne
menja od pokretanja do pokretanja.

Pravila: knowledge/pravila/pretraga/a_star.md (A* nad prostorom stanja)
"""


def valid_move(node, tabla):
    if node[0] < 0 or node[0] > 7 or node[1] < 0 or node[1] > 7 or tabla[node[0]][node[1]] == 1:
        return False
    return True


def get_destination(node, tabla):
    all_destinations = [(node[0] - 2, node[1] - 1), (node[0] - 2, node[1] + 1),
                        (node[0] - 1, node[1] - 2), (node[0] - 1, node[1] + 2),
                        (node[0] + 1, node[1] - 2), (node[0] + 1, node[1] + 2),
                        (node[0] + 2, node[1] - 1), (node[0] + 2, node[1] + 1)]
    return list(x for x in all_destinations if valid_move(x, tabla))


def h_function(node):
    return 7 - node[0]


def a_star(start, tabla):
    found_end = False
    open_set = set()
    closed_set = set()
    g = {}
    prev_nodes = {}
    g[start] = 0
    prev_nodes[start] = None
    open_set.add(tuple(start, ))
    while len(open_set) > 0 and (not found_end):
        node = None
        for next_node in open_set:
            if node is None or g[next_node] + h_function(next_node) < g[node] + h_function(node):
                node = next_node
        if node[0] == 7:
            found_end = True
            break
        for destination in get_destination(node, tabla):
            if destination not in open_set and destination not in closed_set:
                open_set.add(destination)
                prev_nodes[destination] = node
                g[destination] = g[node] + 3
            else:
                if g[destination] > g[node] + 3:
                    g[destination] = g[node] + 3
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
    tabla = [[0, 0, 0, 0, 0, 0, 0, 0],
             [0, 0, 0, 0, 0, 1, 0, 0],
             [0, 0, 1, 0, 0, 0, 0, 0],
             [1, 0, 0, 0, 0, 0, 1, 0],
             [0, 0, 0, 0, 0, 0, 0, 0],
             [0, 0, 1, 0, 0, 0, 0, 0],
             [0, 0, 0, 1, 0, 1, 0, 0],
             [0, 1, 0, 0, 0, 0, 0, 0]]
    path = a_star((0, 3), tabla)
    print(path)
    # očekivano: [(0, 3), (2, 4), (4, 3), (6, 2), (7, 4)]
