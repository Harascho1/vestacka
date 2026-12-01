"""Lab vežba 3 – Zadatak 15: Ojlerov put

Proverava da li neusmereni graf sadrži Ojlerov put, tj. put koji svaku
granu obilazi tačno jednom.

Ojlerov put postoji ako su ispunjena oba uslova:
- svi čvorovi koji imaju bar jednu granu su u istom povezanom delu grafa,
- broj čvorova neparnog stepena je 0 ili 2.

Stepen čvora je broj grana koje iz njega izlaze, tj. dužina liste
sledbenika. Oba uslova se proveravaju jednim obilaskom po širini. Obilazak
kreće iz prvog čvora koji ima grane, a pri obradi svakog čvora broji se da
li je njegov stepen neparan. Posle obilaska svi čvorovi sa granama moraju
biti posećeni.

Graf može imati više grana između ista dva čvora (kao Kenigsberški
mostovi). Tada se sused navodi više puta u listi.
"""

import queue


def ima_ojlerov_put(graph):
    sa_granama = [node for node in graph if graph[node]]
    if not sa_granama:
        return True
    start = sa_granama[0]
    queue_nodes = queue.Queue(len(graph))
    visited = set()
    visited.add(start)
    queue_nodes.put(start)
    neparnih = 0
    while not queue_nodes.empty():
        node = queue_nodes.get()
        neparnih += len(graph[node]) % 2
        for dest in graph[node]:
            if dest not in visited:
                visited.add(dest)
                queue_nodes.put(dest)
    povezan = all(node in visited for node in sa_granama)
    return povezan and neparnih in (0, 2)


if __name__ == "__main__":
    # „Kućica” koja se crta bez podizanja olovke: A i B su neparnog stepena.
    kucica = {
        "A": ["B", "C", "D"],
        "B": ["A", "C", "D"],
        "C": ["A", "B", "D", "E"],
        "D": ["A", "B", "C", "E"],
        "E": ["C", "D"],
    }
    print(ima_ojlerov_put(kucica))
    # očekivano: True

    # Kenigsberški mostovi: sva četiri čvora su neparnog stepena.
    kenigsberg = {
        "A": ["B", "B", "C", "C", "D"],
        "B": ["A", "A", "D"],
        "C": ["A", "A", "D"],
        "D": ["A", "B", "C"],
    }
    print(ima_ojlerov_put(kenigsberg))
    # očekivano: False

    # Dva odvojena trougla: stepeni su parni, ali graf nije povezan.
    dva_trougla = {
        "A": ["B", "C"], "B": ["A", "C"], "C": ["A", "B"],
        "D": ["E", "F"], "E": ["D", "F"], "F": ["D", "E"],
    }
    print(ima_ojlerov_put(dva_trougla))
    # očekivano: False
