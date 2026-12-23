"""Računske vežbe AT2 – Primer 1: A* nad grafom

Funkcija a_star sa vežbi (AT2 str. 8–11). Graf je oblika
{čvor: (h, [(sledbenik, cena), ...])}. Dva primera sa slajdova:
- graf sa str. 12, poziv a_star(graf, "A", "F"), na slajdu -> ['A', 'B', 'D', 'F'];
- graf sa ilustracije (str. 13), poziv a_star(graf, "A", "J"), na str. 22 put
  ['A', 'B', 'E', 'I', 'J'].

Iz open_set se bira čvor sa najmanjim g + h. Ako se do čvora koji je već
obrađen (closed_set) dođe jeftinijim putem, on se vraća u open_set (na slajdu
označeno sa „!!!”).

Napomena: slajd piše `open_set = set(start)`, a to je skup znakova iz `start`.
Ovde je `open_set = set()` pa `open_set.add(start)`, kao u verziji za problem
konja (str. 30).

Napomena: u prvom grafu putevi A B D F i A C E F koštaju isto (11). U toku
pretrage B i E, pa D i E, imaju isto g + h, a petlja uzima čvor na koji prvo
naiđe u skupu. Redosled skupa stringova se menja od pokretanja do pokretanja
(PYTHONHASHSEED), pa je rezultat jedan od ta dva puta. Zato lab 4 kod
izjednačenja poredi parove (g + h, stanje), vidi a_star.md.

Pravila, red po red: knowledge/pravila/pretraga/a_star.md
"""


def a_star(graf, start, end):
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
            if node is None or g[next_node] + graf[next_node][0] < g[node] + graf[node][0]:
                node = next_node
        if node == end:
            found_end = True
            break
        for (m, cost) in graf[node][1]:
            if m not in open_set and m not in closed_set:
                open_set.add(m)
                prev_nodes[m] = node
                g[m] = g[node] + cost
            else:
                if g[m] > g[node] + cost:
                    g[m] = g[node] + cost
                    prev_nodes[m] = node
                    if m in closed_set:
                        closed_set.remove(m)
                        open_set.add(m)
        open_set.remove(node)
        closed_set.add(node)
    path = []
    if found_end:
        prev = end
        while prev_nodes[prev] is not None:
            path.append(prev)
            prev = prev_nodes[prev]
        path.append(start)
        path.reverse()
    return path


if __name__ == "__main__":
    graf = {
        "A": (9, [("B", 4), ("C", 6)]),
        "B": (6, [("D", 4), ("A", 2)]),
        "C": (2, [("D", 4), ("E", 1)]),
        "D": (2, [("E", 2), ("F", 3)]),
        "E": (3, [("F", 4)]),
        "F": (0, [("A", 1)]),
    }
    path = a_star(graf, "A", "F")
    print(path)
    # očekivano: ['A', 'B', 'D', 'F'] (kao na slajdu) ili ['A', 'C', 'E', 'F'],
    # zavisi od pokretanja; oba puta koštaju 11

    graf = {
        "A": (9, [("B", 4), ("C", 6)]),
        "B": (6, [("D", 4), ("E", 2)]),
        "C": (7, [("G", 4), ("F", 6)]),
        "D": (4, [("H", 4)]),
        "E": (8, [("G", 5), ("I", 5)]),
        "F": (3, [("J", 4)]),
        "G": (4, [("J", 5)]),
        "H": (4, []),
        "I": (3, [("J", 3)]),
        "J": (0, []),
    }
    path = a_star(graf, "A", "J")
    print(path)
    # očekivano: ['A', 'B', 'E', 'I', 'J']
