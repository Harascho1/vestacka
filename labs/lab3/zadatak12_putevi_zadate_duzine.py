"""Lab vežba 3 – Zadatak 12: putevi zadate dužine

Vraća sve puteve dužine `duzina` (broj grana) između čvorova `start` i `end`
u neusmerenom grafu. Čvor se ne ponavlja unutar puta.

Izmena depth_first_search sa vežbi:
- stek čuva puteve, a umesto skupa posećenih čvorova proverava se da li je
  čvor već na putu,
- put koji je stigao do `end` se ne produžava (`end` bi se ponovio). Upisuje
  se u rezultat ako ima tačno zadatu dužinu,
- put koji je već dugačak `duzina` grana se ne produžava,
- traženje se ne prekida kod prvog rešenja, nego se skupljaju svi putevi.
"""

import queue


def putevi_zadate_duzine(graph, start, end, duzina):
    stack_paths = queue.LifoQueue()
    stack_paths.put([start])
    putevi = []
    while not stack_paths.empty():
        path = stack_paths.get()
        if path[-1] == end:
            if len(path) - 1 == duzina:
                putevi.append(path)
        elif len(path) - 1 < duzina:
            for dest in reversed(graph[path[-1]]):
                if dest not in path:
                    stack_paths.put(path + [dest])
    return putevi


if __name__ == "__main__":
    # Neusmeren graf (graph_simple sa vežbi, grane u oba smera).
    graf = {
        "A": ["B", "C"],
        "B": ["A", "D", "E"],
        "C": ["A", "F", "G"],
        "D": ["B", "H"],
        "E": ["B", "G", "I"],
        "F": ["C", "J"],
        "G": ["C", "E", "J"],
        "H": ["D"],
        "I": ["E", "J"],
        "J": ["F", "G", "I"],
    }
    print(putevi_zadate_duzine(graf, "A", "J", 3))
    # očekivano: [['A', 'C', 'F', 'J'], ['A', 'C', 'G', 'J']]
    print(putevi_zadate_duzine(graf, "A", "J", 4))
    # očekivano: [['A', 'B', 'E', 'G', 'J'], ['A', 'B', 'E', 'I', 'J']]
    print(putevi_zadate_duzine(graf, "A", "J", 5))
    # očekivano: [['A', 'C', 'G', 'E', 'I', 'J']]
    print(putevi_zadate_duzine(graf, "A", "J", 2))
    # očekivano: []
