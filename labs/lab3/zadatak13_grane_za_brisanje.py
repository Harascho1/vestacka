"""Lab vežba 3 – Zadatak 13: grane čijim brisanjem graf postaje acikličan

Vraća listu grana usmerenog grafa koje treba obrisati da bi se eliminisali
svi ciklusi.

Ciklus postoji ako se u obilasku po dubini dođe do čvora koji je na
trenutnom putu od korena (povratna grana). Kad se obrišu sve povratne grane,
ostaju grane koje uvek vode „naniže” u odnosu na redosled obilaska, pa
ciklus više ne može da se zatvori.

Izmena depth_first_search sa vežbi:
- nema ciljnog čvora. Obilazak se pokreće iz svakog još neposećenog čvora,
  da bi se pokrio ceo graf,
- na steku (queue.LifoQueue, kao na vežbama) su grane (node, dest), a ne
  čvorovi. Grana se proverava tek kad se skine sa steka, pa se grane
  obrađuju istim redom kao u rekurzivnom obilasku po dubini,
- kad se uđe u čvor, na stek se prvo stavlja oznaka (čvor, None), pa
  njegove grane u obrnutom redu (reversed, kao na vežbama). Oznaka se skida
  tek kad su obrađene sve grane čvora i tada čvor izlazi sa puta,
- skup `na_putu` je trenutni put od korena.
"""

import queue


def grane_za_brisanje(graph):
    stack_nodes = queue.LifoQueue()
    visited = set()
    na_putu = set()
    grane = list()
    for koren in graph:
        if koren not in visited:
            stack_nodes.put((None, koren))
        while not stack_nodes.empty():
            node, dest = stack_nodes.get()
            if dest is None:
                na_putu.remove(node)
            elif dest in na_putu:
                grane.append((node, dest))
            elif dest not in visited:
                visited.add(dest)
                na_putu.add(dest)
                stack_nodes.put((dest, None))
                for sledbenik in reversed(graph[dest]):
                    stack_nodes.put((dest, sledbenik))
    return grane


if __name__ == "__main__":
    # Tri ciklusa: A B C A, B D E B i D E F D.
    graf = {
        "A": ["B"],
        "B": ["C", "D"],
        "C": ["A"],
        "D": ["E"],
        "E": ["B", "F"],
        "F": ["D"],
    }
    print(grane_za_brisanje(graf))
    # očekivano: [('C', 'A'), ('E', 'B'), ('F', 'D')]

    # Usmereni graf sa računskih vežbi (graph_simple) nema ciklusa.
    aciklican = {
        "A": ["B", "C"],
        "B": ["D", "E"],
        "C": ["F", "G"],
        "D": ["H"],
        "E": ["G", "I"],
        "F": ["J"],
        "G": ["J"],
        "H": [],
        "I": ["J"],
        "J": [],
    }
    print(grane_za_brisanje(aciklican))
    # očekivano: []
