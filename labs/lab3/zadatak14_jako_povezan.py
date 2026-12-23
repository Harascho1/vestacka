"""Lab vežba 3 – Zadatak 14: jako povezan graf

Proverava da li je usmereni graf jako povezan, tj. da li postoji put između
bilo koja dva čvora.

Graf je jako povezan ako se iz polaznog čvora S može stići do svih čvorova i
ako se iz svakog čvora može vratiti u S. Obe stvari se proveravaju jednim
obilaskom po dubini iz S:
- `redni_broj[v]` je redosled u kome je obilazak otkrio čvor v,
- `najmanji[v]` je najmanji redni broj do koga se može stići iz podstabla
  čvora v (podstablo plus jedna grana iz njega).

Kad se završi obrada čvora v (koji nije S), važi sledeće. Ako je
`najmanji[v] == redni_broj[v]`, nijedna grana iz podstabla ne vodi na čvor
otkriven pre v. Iz v se tada ne može vratiti u S, pa graf nije jako
povezan. U suprotnom se `najmanji[v]` prenosi roditelju.

Izmena depth_first_search sa vežbi: nema ciljnog čvora, a na steku
(queue.LifoQueue, kao na vežbama) su trojke (roditelj, čvor, zavrsen). Kad
se uđe u čvor, na stek se prvo stavlja oznaka kraja (roditelj, čvor, True),
pa grane ka sledbenicima u obrnutom redu (reversed, kao na vežbama). Oznaka
se skida tek kad je obrada svih sledbenika završena, a u njoj je i roditelj
kome se prenosi `najmanji`.
"""

import queue


def jako_povezan(graph):
    start = next(iter(graph))
    stack_nodes = queue.LifoQueue()
    redni_broj = dict()
    najmanji = dict()
    stack_nodes.put((None, start, False))
    while not stack_nodes.empty():
        roditelj, node, zavrsen = stack_nodes.get()
        if zavrsen:
            if roditelj is not None:
                if najmanji[node] == redni_broj[node]:
                    return False
                najmanji[roditelj] = min(najmanji[roditelj], najmanji[node])
        elif node not in redni_broj:
            redni_broj[node] = len(redni_broj)
            najmanji[node] = redni_broj[node]
            stack_nodes.put((roditelj, node, True))
            for dest in reversed(graph[node]):
                stack_nodes.put((node, dest, False))
        else:
            najmanji[roditelj] = min(najmanji[roditelj], redni_broj[node])
    return len(redni_broj) == len(graph)


if __name__ == "__main__":
    jako = {
        "A": ["B"],
        "B": ["C"],
        "C": ["A", "D"],
        "D": ["B"],
    }
    print(jako_povezan(jako))
    # očekivano: True

    # Iz D se ne može vratiti u A, B ni C.
    nije = {
        "A": ["B"],
        "B": ["C"],
        "C": ["A", "D"],
        "D": [],
    }
    print(jako_povezan(nije))
    # očekivano: False

    # Iz A se ne može stići do D.
    nedostupan = {
        "A": ["B"],
        "B": ["A"],
        "D": ["A"],
    }
    print(jako_povezan(nedostupan))
    # očekivano: False
