"""Lab vežba 3 – Zadatak 9: broj čvorova na zadatoj dužini puta

Vraća broj čvorova do kojih se od zadatog čvora može doći putem čija je
dužina (broj grana) jednaka zadatoj vrednosti.

Po tekstu vežbe se čvor ne ponavlja unutar puta. Izmena
breadth_first_search sa vežbi:
- red čuva puteve, a umesto skupa posećenih čvorova proverava se da li je
  čvor već na putu,
- put dužine `duzina` se ne produžava. Tako se obilaze samo neophodni
  čvorovi: ništa dublje od zadate dužine se ne generiše.

Isti čvor može biti kraj više puteva iste dužine, pa se krajevi skupljaju u
skup i broje se različiti čvorovi.
"""

import queue


def broj_cvorova_na_duzini(graph, start, duzina):
    queue_paths = queue.Queue()
    queue_paths.put([start])
    krajevi = set()
    while not queue_paths.empty():
        path = queue_paths.get()
        if len(path) - 1 == duzina:
            krajevi.add(path[-1])
        else:
            for dest in graph[path[-1]]:
                if dest not in path:
                    queue_paths.put(path + [dest])
    return len(krajevi)


if __name__ == "__main__":
    # Usmereni graf sa računskih vežbi (graph_simple).
    graf = {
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
    print(broj_cvorova_na_duzini(graf, "A", 2))
    # očekivano: 4   (D, E, F, G)
    print(broj_cvorova_na_duzini(graf, "A", 3))
    # očekivano: 4   (H, G, I, J; G preko B E, J preko C F i C G)
    print(broj_cvorova_na_duzini(graf, "A", 4))
    # očekivano: 1   (J preko B E G i B E I)
    print(broj_cvorova_na_duzini(graf, "A", 0))
    # očekivano: 1   (sam čvor A)
